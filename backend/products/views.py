from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q, F
from django.core.cache import cache
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from .models import Category, Product, ProductFavorite, StockAlert, Cart, CartItem
from .serializers import (
    CategorySerializer, ProductSerializer, ProductListSerializer,
    ProductFavoriteSerializer, StockAlertSerializer, CartSerializer, CartItemSerializer
)


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']
    
    @method_decorator(cache_page(60 * 15))  # 缓存15分钟
    def list(self, request, *args, **kwargs):
        """分类列表（带缓存）"""
        return super().list(request, *args, **kwargs)


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status', 'anime_ip']
    search_fields = ['name', 'description', 'anime_ip']
    ordering_fields = ['price', 'created_at', 'view_count']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """优化查询，使用select_related和prefetch_related"""
        queryset = Product.objects.select_related('category', 'created_by').prefetch_related('favorited_by')
        return queryset
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
        # 清除相关缓存
        cache.delete_many([
            'product_list_cache',
            f"category_{serializer.validated_data.get('category_id')}_products"
        ])
    
    @method_decorator(cache_page(60 * 10))  # 缓存10分钟
    def list(self, request, *args, **kwargs):
        """商品列表（带缓存，仅对GET请求）"""
        return super().list(request, *args, **kwargs)
    
    def retrieve(self, request, *args, **kwargs):
        """增加浏览量"""
        instance = self.get_object()
        instance.view_count += 1
        instance.save(update_fields=['view_count'])
        return super().retrieve(request, *args, **kwargs)
    
    @action(detail=True, methods=['post', 'delete'])
    def favorite(self, request, pk=None):
        """收藏/取消收藏商品"""
        product = self.get_object()
        user = request.user
        
        if request.method == 'POST':
            favorite, created = ProductFavorite.objects.get_or_create(
                user=user, product=product
            )
            if created:
                return Response({'message': '收藏成功'}, status=status.HTTP_201_CREATED)
            return Response({'message': '已收藏'}, status=status.HTTP_200_OK)
        else:
            ProductFavorite.objects.filter(user=user, product=product).delete()
            return Response({'message': '取消收藏'}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def favorites(self, request):
        """获取用户收藏列表"""
        favorites = ProductFavorite.objects.filter(user=request.user)
        serializer = ProductFavoriteSerializer(favorites, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def low_stock(self, request):
        """获取库存不足商品列表（管理员）"""
        if not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        products = Product.objects.filter(stock__lte=F('stock_threshold'))
        serializer = ProductSerializer(products, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def check_stock_alerts(self, request):
        """检查并创建库存预警（管理员）"""
        if not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        low_stock_products = Product.objects.filter(
            stock__lte=F('stock_threshold')
        )
        
        alerts_created = 0
        for product in low_stock_products:
            # 检查是否已有未解决的预警
            existing_alert = StockAlert.objects.filter(
                product=product, is_resolved=False
            ).first()
            
            if not existing_alert:
                StockAlert.objects.create(
                    product=product,
                    current_stock=product.stock,
                    threshold=product.stock_threshold
                )
                alerts_created += 1
        
        return Response({
            'message': f'检查完成，创建了 {alerts_created} 个预警'
        })


class CartViewSet(viewsets.ModelViewSet):
    """购物车视图集"""
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)
    
    def get_object(self):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        return cart
    
    @action(detail=False, methods=['get'])
    def my_cart(self, request):
        """获取当前用户的购物车"""
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(cart)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def add_item(self, request):
        """添加商品到购物车"""
        cart, created = Cart.objects.get_or_create(user=request.user)
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        
        try:
            product = Product.objects.get(id=product_id, status='active')
        except Product.DoesNotExist:
            return Response(
                {'error': '商品不存在或已下架'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if product.stock < quantity:
            return Response(
                {'error': '库存不足'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            if cart_item.quantity > product.stock:
                cart_item.quantity = product.stock
            cart_item.save()
        
        serializer = CartItemSerializer(cart_item)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)
    
    @action(detail=False, methods=['put'])
    def update_item(self, request):
        """更新购物车项数量"""
        cart, _ = Cart.objects.get_or_create(user=request.user)
        item_id = request.data.get('item_id')
        quantity = int(request.data.get('quantity', 1))
        
        try:
            cart_item = CartItem.objects.get(id=item_id, cart=cart)
        except CartItem.DoesNotExist:
            return Response(
                {'error': '购物车项不存在'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if quantity <= 0:
            cart_item.delete()
            return Response({'message': '已从购物车移除'})
        
        if quantity > cart_item.product.stock:
            return Response(
                {'error': '库存不足'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        cart_item.quantity = quantity
        cart_item.save()
        
        serializer = CartItemSerializer(cart_item)
        return Response(serializer.data)
    
    @action(detail=False, methods=['delete'])
    def remove_item(self, request):
        """从购物车移除商品"""
        cart, _ = Cart.objects.get_or_create(user=request.user)
        item_id = request.query_params.get('item_id')
        
        try:
            cart_item = CartItem.objects.get(id=item_id, cart=cart)
            cart_item.delete()
            return Response({'message': '已从购物车移除'})
        except CartItem.DoesNotExist:
            return Response(
                {'error': '购物车项不存在'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=False, methods=['delete'])
    def clear(self, request):
        """清空购物车"""
        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart.items.all().delete()
        return Response({'message': '购物车已清空'})


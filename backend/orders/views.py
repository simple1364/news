from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import transaction
from django.utils import timezone
from .models import Order, OrderItem, Refund
from .serializers import OrderSerializer, OrderCreateSerializer, RefundSerializer
from products.models import Product


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Order.objects.all()
        return Order.objects.filter(user=user)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return OrderCreateSerializer
        return OrderSerializer
    
    @transaction.atomic
    def create(self, request):
        """创建订单"""
        serializer = OrderCreateSerializer(data=request.data)
        if serializer.is_valid():
            items_data = serializer.validated_data['items']
            total_amount = 0
            order_items = []
            
            # 验证商品和库存
            for item_data in items_data:
                product_id = item_data.get('product_id')
                quantity = item_data.get('quantity')
                
                try:
                    product = Product.objects.select_for_update().get(id=product_id, status='active')
                except Product.DoesNotExist:
                    return Response(
                        {'error': f'商品 {product_id} 不存在或已下架'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
                if product.stock < quantity:
                    return Response(
                        {'error': f'商品 {product.name} 库存不足'},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
                price = product.price
                subtotal = price * quantity
                total_amount += subtotal
                
                order_items.append({
                    'product': product,
                    'quantity': quantity,
                    'price': price,
                    'subtotal': subtotal
                })
            
            # 创建订单
            order = Order.objects.create(
                user=request.user,
                total_amount=total_amount,
                shipping_address=serializer.validated_data['shipping_address'],
                shipping_name=serializer.validated_data['shipping_name'],
                shipping_phone=serializer.validated_data['shipping_phone'],
                remark=serializer.validated_data.get('remark', '')
            )
            
            # 创建订单项并扣减库存
            for item_data in order_items:
                OrderItem.objects.create(
                    order=order,
                    **item_data
                )
                item_data['product'].stock -= item_data['quantity']
                item_data['product'].save()
            
            return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def pay(self, request, pk=None):
        """支付订单"""
        order = self.get_object()
        if order.user != request.user:
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        if order.status != 'pending':
            return Response({'error': '订单状态不允许支付'}, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = 'paid'
        order.paid_at = timezone.now()
        order.save()
        
        return Response({'message': '支付成功', 'order': OrderSerializer(order).data})
    
    @action(detail=True, methods=['post'])
    def ship(self, request, pk=None):
        """发货（管理员）"""
        order = self.get_object()
        if not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        if order.status not in ['paid', 'processing']:
            return Response({'error': '订单状态不允许发货'}, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = 'shipped'
        order.shipped_at = timezone.now()
        order.save()
        
        return Response({'message': '发货成功', 'order': OrderSerializer(order).data})
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """取消订单"""
        order = self.get_object()
        if order.user != request.user and not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        if order.status in ['delivered', 'cancelled', 'refunded']:
            return Response({'error': '订单状态不允许取消'}, status=status.HTTP_400_BAD_REQUEST)
        
        # 恢复库存
        if order.status == 'paid':
            for item in order.items.all():
                item.product.stock += item.quantity
                item.product.save()
        
        order.status = 'cancelled'
        order.save()
        
        return Response({'message': '订单已取消', 'order': OrderSerializer(order).data})
    
    @action(detail=True, methods=['get'])
    def refund_application(self, request, pk=None):
        """查看退款申请"""
        order = self.get_object()
        if order.user != request.user and not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            refund = order.refund
            return Response(RefundSerializer(refund).data)
        except Refund.DoesNotExist:
            return Response({'message': '暂无退款申请'})


class RefundViewSet(viewsets.ModelViewSet):
    serializer_class = RefundSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin():
            return Refund.objects.all()
        return Refund.objects.filter(order__user=user)
    
    @transaction.atomic
    def create(self, request):
        """申请退款"""
        order_id = request.data.get('order')
        try:
            order = Order.objects.get(id=order_id, user=request.user)
        except Order.DoesNotExist:
            return Response({'error': '订单不存在'}, status=status.HTTP_404_NOT_FOUND)
        
        if order.status not in ['paid', 'shipped', 'delivered']:
            return Response({'error': '订单状态不允许退款'}, status=status.HTTP_400_BAD_REQUEST)
        
        if hasattr(order, 'refund'):
            return Response({'error': '该订单已有退款申请'}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            refund = serializer.save(order=order, amount=order.total_amount)
            order.status = 'refunded'
            order.save()
            return Response(RefundSerializer(refund).data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """批准退款（管理员）"""
        refund = self.get_object()
        if not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        if refund.status != 'pending':
            return Response({'error': '退款申请状态不允许操作'}, status=status.HTTP_400_BAD_REQUEST)
        
        refund.status = 'approved'
        refund.processed_at = timezone.now()
        refund.remark = request.data.get('remark', '')
        refund.save()
        
        return Response({'message': '退款已批准', 'refund': RefundSerializer(refund).data})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """拒绝退款（管理员）"""
        refund = self.get_object()
        if not request.user.is_admin():
            return Response({'error': '权限不足'}, status=status.HTTP_403_FORBIDDEN)
        
        if refund.status != 'pending':
            return Response({'error': '退款申请状态不允许操作'}, status=status.HTTP_400_BAD_REQUEST)
        
        refund.status = 'rejected'
        refund.processed_at = timezone.now()
        refund.remark = request.data.get('remark', '')
        refund.save()
        
        return Response({'message': '退款已拒绝', 'refund': RefundSerializer(refund).data})


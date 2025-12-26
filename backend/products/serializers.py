from rest_framework import serializers
from .models import Category, Product, ProductFavorite, StockAlert, Cart, CartItem


class CategorySerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'parent', 'children', 'created_at']
    
    def get_children(self, obj):
        children = obj.children.all()
        return CategorySerializer(children, many=True).data if children.exists() else []


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    is_favorited = serializers.SerializerMethodField()
    is_low_stock = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'category', 'category_name',
                  'price', 'stock', 'stock_threshold', 'image', 'images',
                  'anime_ip', 'status', 'created_by', 'created_at', 'updated_at',
                  'view_count', 'is_favorited', 'is_low_stock']
        read_only_fields = ['created_by', 'created_at', 'updated_at', 'view_count']
    
    def get_is_favorited(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return ProductFavorite.objects.filter(user=request.user, product=obj).exists()
        return False
    
    def get_is_low_stock(self, obj):
        return obj.is_low_stock()


class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'stock', 'image', 'anime_ip', 
                  'status', 'category_name', 'view_count', 'created_at']


class ProductFavoriteSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    
    class Meta:
        model = ProductFavorite
        fields = ['id', 'product', 'created_at']


class StockAlertSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = StockAlert
        fields = ['id', 'product', 'product_name', 'current_stock', 'threshold',
                  'is_resolved', 'created_at', 'resolved_at']


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    subtotal = serializers.SerializerMethodField()
    
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'product_id', 'quantity', 'subtotal', 
                  'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']
    
    def get_subtotal(self, obj):
        return float(obj.get_subtotal())
    
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("数量必须大于0")
        return value


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_amount = serializers.SerializerMethodField()
    total_quantity = serializers.SerializerMethodField()
    
    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'total_amount', 'total_quantity',
                  'created_at', 'updated_at']
        read_only_fields = ['user', 'created_at', 'updated_at']
    
    def get_total_amount(self, obj):
        return float(obj.get_total_amount())
    
    def get_total_quantity(self, obj):
        return obj.get_total_quantity()


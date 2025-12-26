from rest_framework import serializers
from .models import Order, OrderItem, Refund
from products.serializers import ProductListSerializer


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_id', 'quantity', 'price', 'subtotal']
        read_only_fields = ['price', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    user_username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'order_no', 'user', 'user_username', 'status', 'total_amount',
                  'shipping_address', 'shipping_name', 'shipping_phone', 'remark',
                  'items', 'created_at', 'updated_at', 'paid_at', 'shipped_at']
        read_only_fields = ['order_no', 'user', 'created_at', 'updated_at', 
                           'paid_at', 'shipped_at']


class OrderCreateSerializer(serializers.Serializer):
    """订单创建序列化器"""
    items = serializers.ListField(
        child=serializers.DictField()
    )
    shipping_address = serializers.CharField()
    shipping_name = serializers.CharField()
    shipping_phone = serializers.CharField()
    remark = serializers.CharField(required=False, allow_blank=True)
    
    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("订单项不能为空")
        for item in value:
            if 'product_id' not in item or 'quantity' not in item:
                raise serializers.ValidationError("订单项必须包含product_id和quantity")
        return value


class RefundSerializer(serializers.ModelSerializer):
    order_no = serializers.CharField(source='order.order_no', read_only=True)
    
    class Meta:
        model = Refund
        fields = ['id', 'order', 'order_no', 'reason', 'amount', 'status',
                  'created_at', 'processed_at', 'remark']
        read_only_fields = ['status', 'processed_at', 'remark']


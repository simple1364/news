from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator
from products.models import Product

User = get_user_model()


class Order(models.Model):
    """订单模型"""
    STATUS_CHOICES = [
        ('pending', '待付款'),
        ('paid', '已付款'),
        ('processing', '处理中'),
        ('shipped', '已发货'),
        ('delivered', '已送达'),
        ('cancelled', '已取消'),
        ('refunded', '已退款'),
    ]
    
    order_no = models.CharField(max_length=32, unique=True, verbose_name='订单号')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders',
                            verbose_name='用户')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, 
                             default='pending', verbose_name='订单状态')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, 
                                      validators=[MinValueValidator(0)],
                                      verbose_name='订单总额')
    shipping_address = models.TextField(verbose_name='收货地址')
    shipping_name = models.CharField(max_length=50, verbose_name='收货人姓名')
    shipping_phone = models.CharField(max_length=11, verbose_name='收货人电话')
    remark = models.TextField(blank=True, verbose_name='备注')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    paid_at = models.DateTimeField(null=True, blank=True, verbose_name='支付时间')
    shipped_at = models.DateTimeField(null=True, blank=True, verbose_name='发货时间')
    
    class Meta:
        db_table = 'orders'
        verbose_name = '订单'
        verbose_name_plural = '订单'
        ordering = ['-created_at']
    
    def __str__(self):
        return f'订单 {self.order_no}'
    
    def generate_order_no(self):
        """生成订单号"""
        import time
        from random import randint
        return f'{int(time.time())}{randint(1000, 9999)}'
    
    def save(self, *args, **kwargs):
        if not self.order_no:
            self.order_no = self.generate_order_no()
        super().save(*args, **kwargs)


class OrderItem(models.Model):
    """订单项模型"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items',
                             verbose_name='订单')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, 
                               related_name='order_items', verbose_name='商品')
    quantity = models.IntegerField(validators=[MinValueValidator(1)], verbose_name='数量')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='单价')
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='小计')
    
    class Meta:
        db_table = 'order_items'
        verbose_name = '订单项'
        verbose_name_plural = '订单项'
    
    def __str__(self):
        return f'{self.order.order_no} - {self.product.name}'


class Refund(models.Model):
    """退款申请模型"""
    STATUS_CHOICES = [
        ('pending', '待审核'),
        ('approved', '已批准'),
        ('rejected', '已拒绝'),
        ('completed', '已完成'),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='refund',
                                verbose_name='订单')
    reason = models.TextField(verbose_name='退款原因')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='退款金额')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, 
                             default='pending', verbose_name='退款状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='申请时间')
    processed_at = models.DateTimeField(null=True, blank=True, verbose_name='处理时间')
    remark = models.TextField(blank=True, verbose_name='处理备注')
    
    class Meta:
        db_table = 'refunds'
        verbose_name = '退款申请'
        verbose_name_plural = '退款申请'


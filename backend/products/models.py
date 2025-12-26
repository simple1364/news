from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import FileExtensionValidator
from anime_store.validators import validate_image_size, validate_image_format

User = get_user_model()


class Category(models.Model):
    """商品分类"""
    name = models.CharField(max_length=50, unique=True, verbose_name='分类名称')
    description = models.TextField(blank=True, verbose_name='分类描述')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, 
                               null=True, blank=True, related_name='children',
                               verbose_name='父分类')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    
    class Meta:
        db_table = 'categories'
        verbose_name = '分类'
        verbose_name_plural = '分类'
    
    def __str__(self):
        return self.name


class Product(models.Model):
    """商品模型"""
    STATUS_CHOICES = [
        ('draft', '草稿'),
        ('active', '上架'),
        ('inactive', '下架'),
    ]
    
    name = models.CharField(max_length=200, verbose_name='商品名称')
    description = models.TextField(verbose_name='商品描述')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, 
                                 null=True, related_name='products',
                                 verbose_name='分类')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='价格')
    stock = models.IntegerField(default=0, verbose_name='库存数量')
    stock_threshold = models.IntegerField(default=10, verbose_name='库存预警阈值')
    image = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name='主图',
        validators=[
            validate_image_size,
            validate_image_format,
            FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png', 'gif', 'webp'])
        ]
    )
    images = models.JSONField(default=list, blank=True, verbose_name='商品图片列表')
    anime_ip = models.CharField(max_length=100, blank=True, verbose_name='动漫IP')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, 
                             default='draft', verbose_name='状态')
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, 
                                   null=True, related_name='created_products',
                                   verbose_name='创建人')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    view_count = models.IntegerField(default=0, verbose_name='浏览次数')
    
    class Meta:
        db_table = 'products'
        verbose_name = '商品'
        verbose_name_plural = '商品'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    def is_low_stock(self):
        """判断是否库存不足"""
        return self.stock <= self.stock_threshold


class ProductFavorite(models.Model):
    """商品收藏"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='收藏时间')
    
    class Meta:
        db_table = 'product_favorites'
        verbose_name = '商品收藏'
        verbose_name_plural = '商品收藏'
        unique_together = ['user', 'product']


class StockAlert(models.Model):
    """库存预警记录"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stock_alerts')
    current_stock = models.IntegerField(verbose_name='当前库存')
    threshold = models.IntegerField(verbose_name='预警阈值')
    is_resolved = models.BooleanField(default=False, verbose_name='是否已解决')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='预警时间')
    resolved_at = models.DateTimeField(null=True, blank=True, verbose_name='解决时间')
    
    class Meta:
        db_table = 'stock_alerts'
        verbose_name = '库存预警'
        verbose_name_plural = '库存预警'
        ordering = ['-created_at']


class Cart(models.Model):
    """购物车"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cart',
                               verbose_name='用户')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        db_table = 'carts'
        verbose_name = '购物车'
        verbose_name_plural = '购物车'
    
    def __str__(self):
        return f'{self.user.username} 的购物车'
    
    def get_total_amount(self):
        """计算购物车总金额"""
        return sum(item.get_subtotal() for item in self.items.all())
    
    def get_total_quantity(self):
        """计算购物车总数量"""
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    """购物车项"""
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items',
                             verbose_name='购物车')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='cart_items',
                               verbose_name='商品')
    quantity = models.IntegerField(default=1, verbose_name='数量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='添加时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        db_table = 'cart_items'
        verbose_name = '购物车项'
        verbose_name_plural = '购物车项'
        unique_together = ['cart', 'product']
    
    def __str__(self):
        return f'{self.cart.user.username} - {self.product.name} x{self.quantity}'
    
    def get_subtotal(self):
        """计算小计"""
        return self.product.price * self.quantity

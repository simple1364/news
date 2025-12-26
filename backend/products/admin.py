from django.contrib import admin
from .models import Category, Product, ProductFavorite, StockAlert, Cart, CartItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'status', 'anime_ip', 'created_at']
    list_filter = ['status', 'category', 'created_at']
    search_fields = ['name', 'anime_ip', 'description']
    readonly_fields = ['created_at', 'updated_at', 'view_count']


@admin.register(ProductFavorite)
class ProductFavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'created_at']
    list_filter = ['created_at']


@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    list_display = ['product', 'current_stock', 'threshold', 'is_resolved', 'created_at']
    list_filter = ['is_resolved', 'created_at']


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ['product', 'quantity', 'created_at', 'updated_at']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'get_total_amount', 'get_total_quantity', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [CartItemInline]
    
    def get_total_amount(self, obj):
        return obj.get_total_amount()
    get_total_amount.short_description = '总金额'
    
    def get_total_quantity(self, obj):
        return obj.get_total_quantity()
    get_total_quantity.short_description = '总数量'


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'quantity', 'get_subtotal', 'created_at']
    list_filter = ['created_at']
    search_fields = ['cart__user__username', 'product__name']
    
    def get_subtotal(self, obj):
        return obj.get_subtotal()
    get_subtotal.short_description = '小计'


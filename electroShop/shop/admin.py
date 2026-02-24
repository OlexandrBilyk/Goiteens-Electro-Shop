from django.contrib import admin
from .models import Product, Category, OrderHistory, Order, OrderItem, ShippingAddress

class AdminProduct(admin.ModelAdmin):
    list_display = ['name', 'price', 'sale', 'stock', 'is_active', 'created_at']
    list_filter = ['price', 'sale', 'category', 'is_active']
    search_fields = ['name', 'category']


class AdminProductInline(admin.TabularInline):
    model = Product
    extra = 1


class AdminCategory(admin.ModelAdmin):
    list_display = ['name']
    list_filter = ['name']
    search_fields = ['name']
    inlines = [AdminProductInline]


class AdminOrder(admin.ModelAdmin):
    list_display = ['status', 'total_price']
    list_filter = ['status']
    search_fields = ['status']


class AdminOrderItem(admin.ModelAdmin):
    list_display = ['product', 'order', 'amount', 'price']
    list_filter = ['amount', 'price']
    search_fields = ['product__name']
    list_select_related = ['product', 'order']


class AdminShippingAddress(admin.ModelAdmin):
    list_display = ['order', 'city', 'address', 'postal_code']
    list_filter = ['city', 'address']
    search_fields = ['city', 'address', 'postal_code']
    list_select_related = ['order']

class AdminOrderHistory(admin.ModelAdmin):
    list_display = ['order', 'user']
    list_filter = ['order__status', 'order__total_price']
    search_fields = ['order__status']
    list_select_related = ['user', 'order']


admin.site.register(Product, AdminProduct)
admin.site.register(Category, AdminCategory)
admin.site.register(Order, AdminOrder)
admin.site.register(OrderItem, AdminOrderItem)
admin.site.register(ShippingAddress, AdminShippingAddress)
admin.site.register(OrderHistory, AdminOrderHistory)
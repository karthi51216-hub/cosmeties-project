
from django.contrib import admin
from .models import Category, Product, ProductImage, CartItem, Wishlist, Order, OrderItem


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'category', 'price', 'offer_price', 'old_price',
        'stock', 'is_featured', 'is_offer_product', 'is_active'
    ]
    list_filter = ['category', 'is_featured', 'is_offer_product', 'is_active']
    search_fields = ['name', 'description', 'short_description']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0



@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'full_name', 'total', 'payment_method', 'is_paid', 'status', 'created_at']
    list_filter = ['payment_method', 'is_paid', 'status', 'created_at']
    search_fields = ['full_name', 'phone', 'razorpay_order_id', 'razorpay_payment_id']

   
admin.site.register(CartItem)
admin.site.register(Wishlist)
admin.site.register(OrderItem)
admin.site.register(ProductImage)
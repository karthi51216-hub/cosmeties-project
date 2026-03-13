

from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    image = models.ImageField(upload_to='shop/categories/', blank=True, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    offer_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/')
    is_featured = models.BooleanField(default=False)
    is_offer_product = models.BooleanField(default=False)
    offer_badge = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def final_price(self):
        return self.offer_price if self.offer_price else self.price


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='products/gallery/')

    def __str__(self):
        return f'{self.product.name} image'


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'

    @property
    def subtotal(self):
        return self.quantity * self.product.final_price


class Wishlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} - {self.product.name}'


class Order(models.Model):
    STATUS_CHOICES = (
        
        ('ordered', 'Ordered'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    )

    PAYMENT_CHOICES = (
        ('card', 'Credit Card'),
        ('netbanking', 'Net Banking'),
        ('upi', 'UPI'),
    )

    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    city = models.CharField(max_length=100, blank=True, null=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=30, choices=PAYMENT_CHOICES, blank=True, null=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='ordered')
    tracking_note = models.CharField(max_length=255, blank=True)
    shipping_method = models.CharField(max_length=100, default='Standard Delivery (3-5 Business days)')
    created_at = models.DateTimeField(auto_now_add=True)
    state = models.CharField(max_length=100, blank=True, null=True)
    pincode = models.CharField(max_length=20, blank=True, null=True)
    last_name = models.CharField(max_length=100, blank=True, null=True)
     
    is_paid = models.BooleanField(default=False)
    razorpay_order_id = models.CharField(max_length=120, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=120, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f'Order #{self.id}'


class OrderItem(models.Model):
 order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
 product = models.ForeignKey(Product, on_delete=models.CASCADE)
 quantity = models.PositiveIntegerField(default=1)
 price = models.DecimalField(max_digits=10, decimal_places=2)
 payment_method = models.CharField(max_length=30, blank=True, null=True)
 shipping_method = models.CharField(max_length=100, default='Standard Delivery (3-5 Business days)')
 tracking_note = models.CharField(max_length=255, blank=True)
 city = models.CharField(max_length=100, blank=True, null=True)
 state = models.CharField(max_length=100, blank=True, null=True)
 pincode = models.CharField(max_length=20, blank=True, null=True)
 last_name = models.CharField(max_length=100, blank=True, null=True)



def __str__(self):
        return f'{self.order.id} - {self.product.name}'

@property
def subtotal(self):
        return self.quantity * self.price
    
    
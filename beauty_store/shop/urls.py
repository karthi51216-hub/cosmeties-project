

from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [

    # shop
    path('', views.shop_page, name='shop'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),

    # cart
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_page, name='cart'),
    path('cart/update/<int:item_id>/<str:action>/', views.update_cart_quantity, name='update_cart_quantity'),
    path('cart/remove/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),

    # checkout
    path('checkout/', views.checkout_page, name='checkout'),
    path('create-razorpay-order/', views.create_razorpay_order, name='create_razorpay_order'),
    path('verify-payment/', views.verify_payment, name='verify_payment'),
    path('tracking/<int:order_id>/', views.order_tracking, name='order_tracking'),
    path('order-success/<int:order_id>/', views.order_success, name='order_success'),
    path('auth/', views.auth_page, name='auth_page'),
    path('logout/', views.logout_view, name='logout'),
]

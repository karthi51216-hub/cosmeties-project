

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Category, CartItem, Wishlist, Order, OrderItem
from django.contrib import messages
import razorpay
from django.contrib.auth import login, logout
from .forms import LoginForm, RegisterForm
from django.contrib.auth.models import User
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.urls import reverse


def shop_page(request):
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    category_slug = request.GET.get('category')
    search = request.GET.get('q')
    sort = request.GET.get('sort')
    selected_category = None

    if category_slug:
        selected_category = Category.objects.filter(slug=category_slug).first()
        products = products.filter(category__slug=category_slug)

    if search:
        products = products.filter(name__icontains=search)

    if sort == 'price_low':
        products = products.order_by('price')
    elif sort == 'price_high':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('-created_at')

    return render(request, 'shop/shop.html', {
        'products': products,
        'categories': categories,
        'selected_category': selected_category,
        'current_sort': sort,
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = Product.objects.filter(
        category=product.category,
        is_active=True
    ).exclude(id=product.id)[:4]

    return render(request, 'shop/product_detail.html', {
        'product': product,
        'related_products': related_products,
    })


def add_to_cart(request, product_id):
  if not request.user.is_authenticated:
    messages.warning(request, "Please login to add products to cart.")
    return redirect(f"{reverse('shop:auth_page')}?next={reverse('shop:checkout')}")

    product = get_object_or_404(Product, id=product_id)
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('shop:checkout') 


def cart_page(request):
    if request.user.is_authenticated:
        cart_items = CartItem.objects.filter(user=request.user)

        if not cart_items.exists():
            default_products = Product.objects.filter(is_active=True)[:3]

            for product in default_products:
                CartItem.objects.get_or_create(
                    user=request.user,
                    product=product,
                    defaults={'quantity': 1}
                )

            cart_items = CartItem.objects.filter(user=request.user)

        total = sum(item.subtotal for item in cart_items)
    else:
        cart_items = []
        total = 0

    return render(request, 'shop/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def update_cart_quantity(request, item_id, action):
    if not request.user.is_authenticated:
        return redirect('shop:auth_page')

    item = CartItem.objects.filter(id=item_id, user=request.user).first()

    if not item:
        return redirect('shop:cart')

    if action == 'plus':
        item.quantity += 1
        item.save()
    elif action == 'minus':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()

    return redirect('shop:cart')


def remove_cart_item(request, item_id):
    if not request.user.is_authenticated:
        return redirect('shop:auth_page')

    item = CartItem.objects.filter(id=item_id, user=request.user).first()

    if item:
        item.delete()

    return redirect('shop:cart')


@login_required
def checkout_page(request):
    cart_items = CartItem.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('shop:cart')

    subtotal = sum(item.subtotal for item in cart_items)
    shipping_charge = 100
    gst = 100
    grand_total = subtotal + shipping_charge + gst

    return render(request, 'shop/checkout.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'shipping_charge': shipping_charge,
        'gst': gst,
        'grand_total': grand_total,
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
    })


@login_required
@require_POST
def create_razorpay_order(request):
    try:
        cart_items = CartItem.objects.filter(user=request.user)

        if not cart_items.exists():
            return JsonResponse({'success': False, 'message': 'Cart is empty'})

        subtotal = sum(item.subtotal for item in cart_items)
        shipping_charge = 100
        gst = 100
        grand_total = subtotal + shipping_charge + gst

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        pincode = request.POST.get('pincode')
        shipping_method = request.POST.get('shipping_method', 'Standard Delivery (3-5 Business days)')
        payment_method = request.POST.get('payment_method', 'card')

        if not first_name or not mobile or not address or not city or not state or not pincode:
            return JsonResponse({'success': False, 'message': 'Please fill all required fields'})

        print("KEY ID FROM SETTINGS:", settings.RAZORPAY_KEY_ID)
        print("KEY SECRET FROM SETTINGS:", settings.RAZORPAY_KEY_SECRET)

        client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

        razorpay_order = client.order.create({
            "amount": int(float(grand_total) * 100),
            "currency": "INR",
            "payment_capture": 1
        })

        order = Order.objects.create(
            user=request.user,
            full_name=first_name,
            last_name=last_name,
            email=request.user.email if request.user.email else "demo@example.com",
            phone=mobile,
            address=address,
            city=city,
            state=state,
            pincode=pincode,
            total=grand_total,
            payment_method=payment_method,
            shipping_method=shipping_method,
            tracking_note='Waiting for payment confirmation.',
            status='ordered',
            razorpay_order_id=razorpay_order['id'],
            is_paid=False,
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.final_price
            )

        return JsonResponse({
            'success': True,
            'order_id': order.id,
            'razorpay_order_id': razorpay_order['id'],
            'amount': int(float(grand_total) * 100),
            'currency': 'INR',
            'name': 'Glowify',
            'description': f'Order #{order.id}',
            'prefill': {
                'name': first_name,
                'email': request.user.email if request.user.email else '',
                'contact': mobile,
            }
        })

    except Exception as e:
        print("CREATE RAZORPAY ORDER ERROR:", str(e))
        return JsonResponse({
            'success': False,
            'message': str(e)
        })


@login_required
@require_POST
def verify_payment(request):
    order_id = request.POST.get('order_id')
    razorpay_payment_id = request.POST.get('razorpay_payment_id')
    razorpay_order_id = request.POST.get('razorpay_order_id')
    razorpay_signature = request.POST.get('razorpay_signature')

    order = get_object_or_404(Order, id=order_id, user=request.user)

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    try:
        client.utility.verify_payment_signature({
            'razorpay_order_id': razorpay_order_id,
            'razorpay_payment_id': razorpay_payment_id,
            'razorpay_signature': razorpay_signature
        })

        order.razorpay_order_id = razorpay_order_id
        order.razorpay_payment_id = razorpay_payment_id
        order.razorpay_signature = razorpay_signature
        order.is_paid = True
        order.status = 'processing'
        order.tracking_note = 'Your order is currently out for delivery and will reach you by 6:00 PM'
        order.save()

        CartItem.objects.filter(user=request.user).delete()

        return JsonResponse({
            'success': True,
            'redirect_url': f'/shop/order-success/{order.id}/'
        })

    except Exception as e:
        print("VERIFY PAYMENT ERROR:", str(e))
        return JsonResponse({
            'success': False,
            'message': str(e)
        })

        return JsonResponse({
            'success': False,
            'message': 'Payment verification failed'
        })

@login_required
def order_tracking(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order_items = order.items.all()

    return render(request, 'shop/order_tracking.html', {
        'order': order,
        'order_items': order_items,
    })



@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order_items = order.items.all()

   
    for item in order_items:
        item.subtotal = item.price * item.quantity

    subtotal = sum(item.subtotal for item in order_items)
    shipping_charge = 100
    gst = 100

    return render(request, 'shop/order_success.html', {
        'order': order,
        'order_items': order_items,
        'subtotal': subtotal,
        'shipping_charge': shipping_charge,
        'gst': gst,
    })




def auth_page(request):
    login_form = LoginForm()
    register_form = RegisterForm()
    active_form = request.GET.get('form', 'login')
    next_url = request.GET.get('next') or request.POST.get('next')

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'login':
            login_form = LoginForm(request, data=request.POST)
            register_form = RegisterForm()
            active_form = 'login'

            if login_form.is_valid():
                user = login_form.get_user()
                login(request, user)
                messages.success(request, "Login successful.")

                if next_url and next_url != 'None':
                    return redirect(next_url)
                return redirect(f"{reverse('shop:auth_page')}?form=login")
            else:
                messages.error(request, "Invalid email or password.")

        elif action == 'register':
            register_form = RegisterForm(request.POST)
            login_form = LoginForm()
            active_form = 'register'

            if register_form.is_valid():
                email = register_form.cleaned_data['username']

                if User.objects.filter(username=email).exists():
                    messages.error(request, "Account already exists with this email.")
                else:
                    user = register_form.save(commit=False)
                    user.set_password(register_form.cleaned_data['password'])
                    user.save()
                    messages.success(request, "Account created successfully.")

                    if next_url and next_url != 'None':
                        return redirect(f"{reverse('shop:auth_page')}?form=login&next={next_url}")
                    return redirect(f"{reverse('shop:auth_page')}?form=login")
            else:
                messages.error(request, "Please fill all fields correctly.")

    return render(request, 'shop/auth.html', {
        'login_form': login_form,
        'register_form': register_form,
        'active_form': active_form,
        'next_url': next_url,
    })


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('shop:auth_page')
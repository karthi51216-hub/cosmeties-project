

from django.shortcuts import render, redirect
from .models import (
    HeroSection, HomeCategory, OfferBanner, AboutPage,
    CoreValue, ContactInfo, FAQ, ContactMessage, IngredientSection
)
from shop.models import Product, Order


def home(request):
    hero_slides = HeroSection.objects.filter(is_active=True).order_by('id')
    ingredient_section = IngredientSection.objects.first()
    categories = HomeCategory.objects.all()
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:6]
    offers = OfferBanner.objects.filter(is_active=True)

    return render(request, 'core/home.html', {
        'hero_slides': hero_slides,
        'ingredient_section': ingredient_section,
        'categories': categories,
        'featured_products': featured_products,
        'offers': offers,
    })


def offers_page(request):
    offer_banners = OfferBanner.objects.filter(is_active=True)
    offer_queryset = list(Product.objects.filter(is_offer_product=True, is_active=True).order_by('id'))

    offer_products = offer_queryset[:3]
    exclusive_offer = offer_queryset[3] if len(offer_queryset) > 3 else None

    return render(request, 'core/offers.html', {
        'offer_banners': offer_banners,
        'offer_products': offer_products,
        'exclusive_offer': exclusive_offer,
    })


def about_page(request):
    about = AboutPage.objects.first()
    values = CoreValue.objects.all()[:3]
    return render(request, 'core/about.html', {
        'about': about,
        'values': values
    })


def contact_page(request):
    contact = ContactInfo.objects.first()
    faqs = FAQ.objects.filter(is_active=True)

    initial_name = ''
    initial_email = ''

    if request.user.is_authenticated:
        initial_name = request.user.username
        initial_email = request.user.email

    if request.method == 'POST':
        ContactMessage.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            mobile=request.POST.get('mobile'),
            message=request.POST.get('message')
        )
        return redirect('core:contact')

    return render(request, 'core/contact.html', {
        'contact': contact,
        'faqs': faqs,
        'initial_name': initial_name,
        'initial_email': initial_email,
    })


def track_order_page(request):
    orders = Order.objects.all().order_by('-created_at')

    # user orders மட்டும் வேண்டும்னா இதை uncomment பண்ணு:
    # if request.user.is_authenticated:
    #     orders = orders.filter(user=request.user)

    return render(request, 'core/track_order.html', {
        'orders': orders
    })


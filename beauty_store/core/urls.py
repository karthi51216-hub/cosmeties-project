
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [

    path('', views.home, name='home'),
    path('offers/', views.offers_page, name='offers'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
    path('track-order/', views.track_order_page, name='track_order'),
    
]
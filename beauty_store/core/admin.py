

# Register your models here.
from django.contrib import admin
from .models import IngredientSection
from .models import (
    SiteSettings, HeroSection, HomeCategory, OfferBanner,
    AboutPage, CoreValue, ContactInfo, FAQ, ContactMessage
)

admin.site.register(SiteSettings)
admin.site.register(HeroSection)
admin.site.register(HomeCategory)
admin.site.register(OfferBanner)
admin.site.register(AboutPage)
admin.site.register(CoreValue)
admin.site.register(ContactInfo)
admin.site.register(FAQ)
admin.site.register(ContactMessage)
admin.site.register(IngredientSection)
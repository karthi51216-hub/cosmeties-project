from django.db import models

# Create your models here.
class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100, default='Glowify')
    logo = models.ImageField(upload_to='site/', blank=True, null=True)
    footer_address = models.TextField(blank=True)
    footer_phone = models.CharField(max_length=30, blank=True)
    footer_email = models.EmailField(blank=True)

    def __str__(self):
        return self.site_name

class HeroSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)
    button_text = models.CharField(max_length=50, default='Shop Now')
    button_link = models.CharField(max_length=200, default='/shop/')
    image = models.ImageField(upload_to='hero/')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title or f"Hero Slide{self.id}"

class HomeCategory(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/')
    description = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class OfferBanner(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='offers/')
    button_text = models.CharField(max_length=50, default='View More')
    button_link = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
class AboutPage(models.Model):
    hero_title = models.CharField(max_length=200)
    hero_subtitle = models.TextField(blank=True)

    story_title = models.CharField(max_length=100, default='Our Story')
    story_text = models.TextField()

    mission_title = models.CharField(max_length=100, default='Our Mission')
    mission_text = models.TextField()

    founder_title = models.CharField(max_length=100, default='Meet the Founder')
    founder_name = models.CharField(max_length=100, blank=True)
    founder_text = models.TextField()

    commitment_title = models.CharField(max_length=150, default='Our Unwavering Commitment')
    commitment_text = models.TextField()

    hero_image = models.ImageField(upload_to='about/', blank=True, null=True)
    story_image = models.ImageField(upload_to='about/', blank=True, null=True)
    founder_image = models.ImageField(upload_to='about/', blank=True, null=True)

    button_text = models.CharField(max_length=100, default='View sustainability Report')
    button_link = models.CharField(max_length=200, blank=True, default='#')

    def __str__(self):
        return 'About Page'

class CoreValue(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.ImageField(upload_to='values/', blank=True, null=True)

    def __str__(self):
        return self.title
    


class ContactInfo(models.Model):
    hero_title = models.CharField(max_length=200, default='Get In Touch')
    hero_subtitle = models.TextField(blank=True)
    hero_image = models.ImageField(upload_to='contact/')
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    phone_two = models.CharField(max_length=30, blank=True)

    def __str__(self):
        return 'Contact Info'

class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.question
class ContactMessage(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=20)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
class IngredientSection(models.Model):
    title = models.CharField(max_length=200, default='Where Luxury Meets Skin Science')
    description = models.TextField()
    image_one = models.ImageField(upload_to='ingredients/')
    image_two = models.ImageField(upload_to='ingredients/')

    def __str__(self):
        return self.title
    

    
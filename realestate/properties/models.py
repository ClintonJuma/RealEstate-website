from django.db import models
from django.urls import reverse


class Property(models.Model):
    PROPERTY_TYPES = [
        ("house", "House"),
        ("apartment", "Apartment"),
        ("villa", "Villa"),
        ("townhouse", "Townhouse"),
        ("land", "Land"),
        ("commercial", "Commercial"),
    ]
    LISTING_TYPES = [("sale", "For sale"), ("rent", "For rent")]
    STATUS_CHOICES = [("available", "Available"), ("reserved", "Reserved"), ("sold", "Sold / Let")]

    title = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=14, decimal_places=2)
    location = models.CharField(max_length=120)
    image = models.ImageField(upload_to="property_images/", blank=True, null=True)
    image_url = models.URLField(blank=True, help_text="Use a full image URL or a site path such as /static/house1.jpg.")
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES, default="house")
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPES, default="sale")
    bedrooms = models.PositiveSmallIntegerField(default=0)
    bathrooms = models.PositiveSmallIntegerField(default=0)
    area_sqm = models.PositiveIntegerField(blank=True, null=True, help_text="Approximate floor area in square metres.")
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="available")
    featured = models.BooleanField(default=False)
    is_demo = models.BooleanField(default=False, help_text="Mark sample portfolio listings as demonstration content.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("property_detail", args=[self.pk])

    @property
    def display_image(self):
        if self.image_url:
            return self.image_url
        if self.image:
            try:
                return self.image.url
            except ValueError:
                pass
        return ""


class Enquiry(models.Model):
    ENQUIRY_TYPES = [("viewing", "Viewing request"), ("price", "Price enquiry"), ("general", "General enquiry")]
    STATUS_CHOICES = [("new", "New"), ("contacted", "Contacted"), ("closed", "Closed")]

    property = models.ForeignKey(Property, on_delete=models.SET_NULL, null=True, blank=True, related_name="enquiries")
    enquiry_type = models.CharField(max_length=12, choices=ENQUIRY_TYPES, default="general")
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    preferred_date = models.DateField(null=True, blank=True)
    message = models.TextField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="new")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} — {self.get_enquiry_type_display()}"

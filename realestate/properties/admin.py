from django.contrib import admin
from .models import Enquiry, Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "property_type", "listing_type", "price", "status", "featured", "is_demo")
    list_filter = ("status", "listing_type", "property_type", "featured", "is_demo")
    search_fields = ("title", "location", "description")
    list_editable = ("status", "featured")
    exclude = ("image",)
    fieldsets = (
        ("Property details", {"fields": ("title", "description", "location", "property_type", "listing_type", "price")}),
        ("Features", {"fields": ("bedrooms", "bathrooms", "area_sqm")}),
        ("Images", {"fields": ("image_url",)}),
        ("Listing status", {"fields": ("status", "featured", "is_demo")}),
    )


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("full_name", "enquiry_type", "property", "email", "phone", "status", "created_at")
    list_filter = ("enquiry_type", "status", "created_at")
    search_fields = ("full_name", "email", "phone", "message", "property__title")
    readonly_fields = ("created_at",)
    list_editable = ("status",)

# Initial schema for the current Real Estate application models.
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Property",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("description", models.TextField()),
                ("price", models.DecimalField(decimal_places=2, max_digits=14)),
                ("location", models.CharField(max_length=120)),
                ("image", models.ImageField(blank=True, null=True, upload_to="property_images/")),
                ("image_url", models.URLField(blank=True, help_text="Use a full image URL or a site path such as /static/house1.jpg.")),
                ("property_type", models.CharField(choices=[("house", "House"), ("apartment", "Apartment"), ("villa", "Villa"), ("townhouse", "Townhouse"), ("land", "Land"), ("commercial", "Commercial")], default="house", max_length=20)),
                ("listing_type", models.CharField(choices=[("sale", "For sale"), ("rent", "For rent")], default="sale", max_length=10)),
                ("bedrooms", models.PositiveSmallIntegerField(default=0)),
                ("bathrooms", models.PositiveSmallIntegerField(default=0)),
                ("area_sqm", models.PositiveIntegerField(blank=True, help_text="Approximate floor area in square metres.", null=True)),
                ("status", models.CharField(choices=[("available", "Available"), ("reserved", "Reserved"), ("sold", "Sold / Let")], default="available", max_length=12)),
                ("featured", models.BooleanField(default=False)),
                ("is_demo", models.BooleanField(default=False, help_text="Mark sample portfolio listings as demonstration content.")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["-featured", "-created_at"]},
        ),
        migrations.CreateModel(
            name="Enquiry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("enquiry_type", models.CharField(choices=[("viewing", "Viewing request"), ("price", "Price enquiry"), ("general", "General enquiry")], default="general", max_length=12)),
                ("full_name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("phone", models.CharField(blank=True, max_length=30)),
                ("preferred_date", models.DateField(blank=True, null=True)),
                ("message", models.TextField()),
                ("status", models.CharField(choices=[("new", "New"), ("contacted", "Contacted"), ("closed", "Closed")], default="new", max_length=12)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("property", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="enquiries", to="properties.property")),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]

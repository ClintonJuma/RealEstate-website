from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings


def add_demo_properties(apps, schema_editor):
    Property = apps.get_model("properties", "Property")
    if Property.objects.exists():
        return
    samples = [
        {
            "title": "Contemporary Family Villa",
            "description": "A spacious demonstration listing with an open-plan living area, generous natural light and room for family life. Contact the team to discuss availability and arrange a viewing.",
            "price": "12000000.00", "location": "Karen, Nairobi", "image_url": "/static/house1.jpg",
            "property_type": "villa", "listing_type": "sale", "bedrooms": 4, "bathrooms": 3, "area_sqm": 220,
            "featured": True, "is_demo": True,
        },
        {
            "title": "Modern City Apartment",
            "description": "A sample apartment listing close to everyday amenities, with a practical layout and comfortable living spaces. Enquire for further details or a viewing.",
            "price": "7000000.00", "location": "Kisumu", "image_url": "/static/house2.jpg",
            "property_type": "apartment", "listing_type": "sale", "bedrooms": 2, "bathrooms": 2, "area_sqm": 95,
            "featured": True, "is_demo": True,
        },
        {
            "title": "Private Garden Bungalow",
            "description": "A sample family home with a private outdoor area and a functional single-level layout. Use the enquiry form to request more information.",
            "price": "9000000.00", "location": "Eldoret", "image_url": "/static/house11.jpg",
            "property_type": "house", "listing_type": "sale", "bedrooms": 3, "bathrooms": 2, "area_sqm": 145,
            "featured": True, "is_demo": True,
        },
    ]
    for sample in samples:
        Property.objects.create(**sample)


class Migration(migrations.Migration):
    dependencies = [("properties", "0002_remove_property_bedrooms_remove_property_date_posted_and_more")]
    operations = [
        migrations.AlterField(
            model_name="property", name="image",
            field=models.ImageField(blank=True, null=True, upload_to="property_images/"),
        ),
        migrations.AddField(model_name="property", name="image_url", field=models.URLField(blank=True, help_text="Use a full image URL or a site path such as /static/house1.jpg.")),
        migrations.AddField(model_name="property", name="property_type", field=models.CharField(choices=[("house", "House"), ("apartment", "Apartment"), ("villa", "Villa"), ("townhouse", "Townhouse"), ("land", "Land"), ("commercial", "Commercial")], default="house", max_length=20)),
        migrations.AddField(model_name="property", name="listing_type", field=models.CharField(choices=[("sale", "For sale"), ("rent", "For rent")], default="sale", max_length=10)),
        migrations.AddField(model_name="property", name="bedrooms", field=models.PositiveSmallIntegerField(default=0)),
        migrations.AddField(model_name="property", name="bathrooms", field=models.PositiveSmallIntegerField(default=0)),
        migrations.AddField(model_name="property", name="area_sqm", field=models.PositiveIntegerField(blank=True, null=True, help_text="Approximate floor area in square metres.")),
        migrations.AddField(model_name="property", name="status", field=models.CharField(choices=[("available", "Available"), ("reserved", "Reserved"), ("sold", "Sold / Let")], default="available", max_length=12)),
        migrations.AddField(model_name="property", name="featured", field=models.BooleanField(default=False)),
        migrations.AddField(model_name="property", name="is_demo", field=models.BooleanField(default=False, help_text="Mark sample portfolio listings as demonstration content.")),
        migrations.AddField(model_name="property", name="created_at", field=models.DateTimeField(auto_now_add=True, null=True)),
        migrations.AddField(model_name="property", name="updated_at", field=models.DateTimeField(auto_now=True, null=True)),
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
        migrations.RunPython(add_demo_properties, migrations.RunPython.noop),
    ]

from django.db import migrations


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
        migrations.RunPython(add_demo_properties, migrations.RunPython.noop),
    ]

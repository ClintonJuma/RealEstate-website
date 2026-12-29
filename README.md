# Zabs Legacy Homes

Responsive Django property-listing and enquiry website. Built on the original Django project and supplied property imagery.

## Features
- Home, about, property catalogue, detail and contact pages.
- Search by keyword/location and filter by property type and sale/rent.
- Property prices, location, bedrooms, bathrooms and floor area.
- Viewing requests and general enquiries stored in PostgreSQL.
- Django admin for managing listings and reviewing enquiries.
- Clearly marked sample listings for demonstration.

## Stack
Django 5.2, PostgreSQL (Neon), Bootstrap 5, WhiteNoise and Gunicorn. Render hosts the Django application; Vercel is not needed for this server-rendered application.

## Local setup
From `realestate/` run:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Production
Configure `SECRET_KEY`, `DATABASE_URL`, `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`. The Render Blueprint expects `DATABASE_URL` to be supplied securely in the Dashboard. Create an administrator with `python manage.py createsuperuser` using a one-off shell or configure the secure bootstrap command if added later.

## Before commercial use
Sample properties and prices are illustrative, not verified inventory. Replace with authorised listings; verify availability, prices, contact information, property descriptions and image rights. Enquiries are saved in the database and accessible in Django admin. Email notifications and payment processing are not configured.

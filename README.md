# Real Estate Listing Website

A Django web application for presenting property listings and basic information pages.

## Purpose

The application provides a property listing page backed by a Django model, alongside home, about, and contact pages. It demonstrates a server-rendered web application with database-backed content and uploaded property images.

## Current functionality

- Property records represented by a Django `Property` model.
- A listing view that retrieves property records from the database.
- Server-rendered home, property listing, about, and contact pages.
- Property image uploads using Django's `ImageField`.

## Technology

- Python
- Django
- SQLite for local development
- Pillow for image handling
- Django templates, HTML and CSS

## Project structure

```text
realestate/
  manage.py
  realestate/
    settings.py
    urls.py
    wsgi.py
    asgi.py
  properties/
    models.py
    views.py
    urls.py
    migrations/
    templates/
    static/
  media/
```

## Run locally

Use Python 3.10 or later.

1. Clone the repository and enter the Django project directory:

   ```bash
   git clone https://github.com/ClintonJuma/RealEstate-website.git
   cd RealEstate-website/realestate
   ```

2. Create and activate a virtual environment.

3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Set development environment variables before starting Django.

   Linux/macOS:

   ```bash
   export DJANGO_SECRET_KEY="$(python -c 'from secrets import token_urlsafe; print(token_urlsafe(50))')"
   export DJANGO_DEBUG=True
   export DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
   ```

   PowerShell:

   ```powershell
   $env:DJANGO_SECRET_KEY = "generate-a-new-local-secret"
   $env:DJANGO_DEBUG = "True"
   $env:DJANGO_ALLOWED_HOSTS = "127.0.0.1,localhost"
   ```

5. Apply migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. Open the local address printed by Django.

## Security and data notes

- Never commit `DJANGO_SECRET_KEY`, production credentials, or a local `.env` file.
- The secret that was previously hard-coded in the public settings file must be considered compromised. Generate a replacement and update any deployment environment variables.
- The repository currently contains a SQLite database file. Inspect and back it up before deciding whether it belongs in version control; this README does not assume that its contents are disposable.
- Uploaded property images are sample project assets. Confirm that you have the right to redistribute them.

## Scope and limitations

This is a demonstration project. The current code documents property listing and informational pages; it does not establish that authentication, payments, booking, production deployment, or automated tests are implemented.

## Topics

django, python, sqlite, web-development, property-listings, django-templates, backend-development

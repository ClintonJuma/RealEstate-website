# Zabs Legacy Homes

**Live website:** https://zabs-legacy-homes.onrender.com  
**Source code:** https://github.com/ClintonJuma/RealEstate-website

A responsive real-estate property discovery and enquiry website built with Django. Visitors can explore property listings, review individual property details, filter the catalogue and contact the team to ask about a property or request a viewing.

## Live demo

Open the deployed application: **[Zabs Legacy Homes](https://zabs-legacy-homes.onrender.com)**

The public website is hosted on Render. The source code and setup instructions are maintained in this GitHub repository.

## Features

- Responsive home, about, property catalogue, property detail and contact pages.
- Property search by keyword and location.
- Catalogue filtering by property type and sale/rent listing type.
- Property information including price, location, bedrooms, bathrooms and floor area.
- Property-specific viewing requests and general enquiries.
- Enquiries saved to PostgreSQL and available for review in Django admin.
- Django admin interface for managing property listings and enquiry records.
- Health-check endpoint at `/healthz/`.
- Clearly marked sample listings for demonstration.

## Technology

- **Backend:** Python, Django 5.2
- **Database:** PostgreSQL hosted on Neon
- **Frontend:** Django templates, HTML, CSS, Bootstrap 5 and JavaScript
- **Application hosting:** Render
- **Static assets:** WhiteNoise

## Repository structure

```text
RealEstate-website/
├── README.md
└── realestate/
    ├── manage.py
    ├── build.sh
    ├── realestate/       # Django project configuration
    └── properties/      # Listings, enquiries, templates and static assets
```

## Run locally

1. Clone the repository and move into the Django application directory:

   ```bash
   git clone https://github.com/ClintonJuma/RealEstate-website.git
   cd RealEstate-website/realestate
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   # Windows
   .venv\\Scripts\\activate
   # macOS/Linux
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure the environment. For local development, Django can use its SQLite fallback when `DATABASE_URL` is not set. For PostgreSQL, provide a valid `DATABASE_URL`. Set a development `SECRET_KEY` and configure `DEBUG` and `ALLOWED_HOSTS` as appropriate.

5. Apply migrations and start the development server:

   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

6. Open http://127.0.0.1:8000/ in your browser.

To create a local administrator account:

```bash
python manage.py createsuperuser
```

## Production configuration

The Render deployment uses Gunicorn and the Django WSGI application. Configure these values securely in the hosting environment:

- `SECRET_KEY`
- `DATABASE_URL`
- `ALLOWED_HOSTS`
- `CSRF_TRUSTED_ORIGINS`
- `DEBUG=False`

Do not commit production credentials, database connection strings or secret keys to the repository.

## Important demo-data notice

The current database contains three demonstration property records. They are illustrative sample listings, not verified properties for sale or rent. Replace them with authorised, accurate listings before using the site commercially. Confirm all prices, availability, descriptions, contact details and image rights with the property owner or authorised agent.

## Current limitations

- Email notifications are not configured; submitted enquiries are stored in the database for administrators to review.
- Payment processing is not implemented.
- Production property inventory must be supplied and verified by the site owner.
- Production media uploads require persistent or external media storage; do not rely on an ephemeral application filesystem for permanent uploads.

## Project status

The deployed site is available at https://zabs-legacy-homes.onrender.com. Features and configuration may evolve as the project is maintained.

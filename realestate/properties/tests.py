from django.test import TestCase
from django.urls import reverse

from .models import Enquiry, Property


class PublicPageTests(TestCase):
    def setUp(self):
        self.property = Property.objects.create(
            title="Sample Family Home",
            description="A test property used by the automated test suite.",
            price="8500000.00",
            location="Nairobi",
            property_type="house",
            listing_type="sale",
            status="available",
        )

    def test_public_pages_render(self):
        for name in ("home", "property_list", "about", "contact"):
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_property_detail_renders(self):
        response = self.client.get(self.property.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.property.title)

    def test_property_search_filters_by_location(self):
        response = self.client.get(reverse("property_list"), {"location": "Nairobi"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.property.title)

        response = self.client.get(reverse("property_list"), {"location": "Mombasa"})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, self.property.title)

    def test_contact_form_saves_general_enquiry(self):
        response = self.client.post(reverse("contact"), {
            "full_name": "Test Visitor",
            "email": "visitor@example.com",
            "phone": "0700000000",
            "message": "This is an automated test enquiry.",
            "website": "",
        })
        self.assertRedirects(response, reverse("enquiry_success"))
        enquiry = Enquiry.objects.get(email="visitor@example.com")
        self.assertEqual(enquiry.enquiry_type, "general")
        self.assertIsNone(enquiry.property)

    def test_property_viewing_form_saves_linked_enquiry(self):
        response = self.client.post(self.property.get_absolute_url(), {
            "full_name": "Test Viewer",
            "email": "viewer@example.com",
            "phone": "0711111111",
            "message": "This is an automated viewing request.",
            "website": "",
            "enquiry_type": "viewing",
        })
        self.assertRedirects(response, reverse("enquiry_success"))
        enquiry = Enquiry.objects.get(email="viewer@example.com")
        self.assertEqual(enquiry.property_id, self.property.id)
        self.assertEqual(enquiry.enquiry_type, "viewing")

    def test_health_endpoint_returns_ok(self):
        response = self.client.get(reverse("healthz"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

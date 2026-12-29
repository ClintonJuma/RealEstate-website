from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("properties/", views.property_list, name="property_list"),
    path("properties/<int:pk>/", views.property_detail, name="property_detail"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("enquiry-sent/", views.enquiry_success, name="enquiry_success"),
    path("healthz/", views.healthz, name="healthz"),
]

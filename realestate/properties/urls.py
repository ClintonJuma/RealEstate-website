from django.urls import path # type: ignore
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/',views.property_list,name="property_list"),
    path('contact/',views.contact,name="contact"),
    path('about/',views.about,name="about"),
]

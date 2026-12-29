from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EnquiryForm
from .models import Enquiry, Property


def home(request):
    featured = Property.objects.filter(status="available", featured=True)[:3]
    if not featured:
        featured = Property.objects.filter(status="available")[:3]
    return render(request, "index.html", {
        "featured_properties": featured,
        "available_count": Property.objects.filter(status="available").count(),
    })


def property_list(request):
    properties = Property.objects.filter(status="available")
    query = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    property_type = request.GET.get("type", "").strip()
    listing_type = request.GET.get("listing", "").strip()
    if query:
        properties = properties.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(location__icontains=query))
    if location:
        properties = properties.filter(location__icontains=location)
    if property_type:
        properties = properties.filter(property_type=property_type)
    if listing_type in {"sale", "rent"}:
        properties = properties.filter(listing_type=listing_type)
    return render(request, "property_list.html", {
        "properties": properties,
        "query": query,
        "location": location,
        "selected_type": property_type,
        "selected_listing": listing_type,
        "property_types": Property.PROPERTY_TYPES,
        "listing_types": Property.LISTING_TYPES,
    })


def property_detail(request, pk):
    property_item = get_object_or_404(Property, pk=pk, status="available")
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        enquiry = form.save(commit=False)
        enquiry.property = property_item
        enquiry.enquiry_type = request.POST.get("enquiry_type", "viewing")
        if enquiry.enquiry_type not in {"viewing", "price"}:
            enquiry.enquiry_type = "viewing"
        enquiry.save()
        return redirect("enquiry_success")
    return render(request, "property_detail.html", {"property": property_item, "form": form})


def contact(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        enquiry = form.save(commit=False)
        enquiry.enquiry_type = "general"
        enquiry.save()
        return redirect("enquiry_success")
    return render(request, "contact.html", {"form": form})


def enquiry_success(request):
    return render(request, "enquiry_success.html")


def about(request):
    return render(request, "about.html")


def healthz(request):
    return JsonResponse({"status": "ok", "service": "zabs-legacy-homes"})

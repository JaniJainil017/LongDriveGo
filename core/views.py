from django.http import JsonResponse
from django.shortcuts import render

from cars.models import Car


def health(request):
    return JsonResponse({"status": "ok"})


def home(request):
    cars = Car.objects.filter(availability=Car.Availability.AVAILABLE)
    return render(request, "base.html", {"cars": cars})

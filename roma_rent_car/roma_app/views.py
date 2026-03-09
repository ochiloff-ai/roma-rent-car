from django.shortcuts import render
from .models import Car

def home(request):
    cars = Car.objects.filter(available=True)
    return render(request, "index.html", {"cars": cars})
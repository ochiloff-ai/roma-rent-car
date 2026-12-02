from django.urls import path

from .views import car_detail, home

urlpatterns = [
    path('', home, name='home'),
    path('cars/<int:car_id>/', car_detail, name='car_detail'),
]

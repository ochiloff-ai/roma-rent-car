from django.contrib import admin

from .models import Booking, Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_per_day', 'available')
    list_filter = ('category', 'available')
    list_editable = ('available',)
    search_fields = ('name',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'car', 'start_date', 'end_date', 'total_price', 'created_at')
    list_filter = ('car',)
    search_fields = ('full_name', 'phone')

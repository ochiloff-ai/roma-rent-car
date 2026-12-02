from django.contrib import admin

from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_per_day', 'available')
    list_filter = ('category', 'available')
    list_editable = ('available',)
    search_fields = ('name',)

from django.contrib import admin
from .models import ClientMessage, clint_message, CarListing


@admin.register(ClientMessage)
class ClientMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'message')
    search_fields = ('name', 'email', 'phone_number')


@admin.register(CarListing)
class CarListingAdmin(admin.ModelAdmin):
    list_display = ('car_name', 'condition', 'fuel_type', 'transmission', 'seats', 'price', 'location', 'distance_run', 'is_available', 'created_at')
    list_filter = ('condition', 'fuel_type', 'transmission', 'is_available', 'location')
    search_fields = ('car_name', 'brand', 'location', 'description')


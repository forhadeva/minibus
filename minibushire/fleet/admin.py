from django.contrib import admin
from .models import Vehicle, QuoteRequest, ContactMessage

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'capacity', 'status')
    list_filter = ('type', 'status')
    search_fields = ('name',)

@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = ('pickup', 'destination', 'pickup_date', 'vehicle_type', 'status', 'created_at')
    list_filter = ('status', 'vehicle_type', 'trip_type')
    search_fields = ('pickup', 'destination')

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject')

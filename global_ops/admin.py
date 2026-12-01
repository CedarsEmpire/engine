from django.contrib import admin
from .models import Zone, Country

@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active']
    list_editable = ['is_active']
    list_filter = ['is_active']

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'zone', 'is_active', 'is_operational']
    list_editable = ['is_active']
    list_filter = ['zone', 'is_active']
    search_fields = ['name', 'code']

from django.contrib import admin
from .models import Contact, SpamReport

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone_number', 'email')
    search_fields = ('name', 'phone_number', 'email')

@admin.register(SpamReport)
class SpamReportAdmin(admin.ModelAdmin):
    list_display = ('reporter_name', 'phone_number', 'created_at')
    search_fields = ('reporter_name', 'phone_number')

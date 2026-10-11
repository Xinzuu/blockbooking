from django.contrib import admin
from .models import OfficeBooking
@admin.register(OfficeBooking)
class OfficeBookingAdmin(admin.ModelAdmin):
    list_display = ("employee_name", "email", "desk_number", "week_start", "created_at")
    list_filter = ("week_start", "desk_number")
    search_fields = ("employee_name", "email")

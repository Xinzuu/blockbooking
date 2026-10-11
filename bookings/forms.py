from django import forms
from django.utils import timezone
from .models import OfficeBooking

class OfficeBookingForm(forms.ModelForm):
    class Meta:
        model = OfficeBooking
        fields = ["employee_name", "email", "desk_number", "week_start", "notes"]
        widgets = {
            "employee_name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@company.com"}),
            "desk_number": forms.Select(choices=[(n, f"Desk {n}") for n in range(1, 21)]),
            "week_start": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.TextInput(attrs={"placeholder": "Optional note"}),
        }

    def clean_week_start(self):
        week_start = self.cleaned_data["week_start"]
        if week_start.weekday() != 0:
            raise forms.ValidationError("Choose a Monday to book the full working week.")
        today = timezone.localdate()
        monday_this_week = today - timezone.timedelta(days=today.weekday())
        if week_start < monday_this_week:
            raise forms.ValidationError("You cannot book a week that has already started.")
        return week_start

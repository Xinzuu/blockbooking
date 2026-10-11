from django.contrib import messages
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render
from django.utils import timezone
from .forms import OfficeBookingForm
from .models import OfficeBooking

def booking_page(request):
    if request.method == "POST":
        form = OfficeBookingForm(request.POST)
        if form.is_valid():
            try:
                with transaction.atomic():
                    form.save()
                messages.success(request, "Your desk is booked for the selected week.")
                return redirect("booking_page")
            except IntegrityError:
                form.add_error("desk_number", "That desk is already booked for this week. Please choose another.")
    else:
        form = OfficeBookingForm()
    upcoming_bookings = OfficeBooking.objects.filter(week_start__gte=timezone.localdate()).order_by("week_start", "desk_number")[:12]
    return render(request, "bookings/booking_page.html", {"form": form, "upcoming_bookings": upcoming_bookings})

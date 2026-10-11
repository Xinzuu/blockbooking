from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import OfficeBooking

class BookingTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("booking_page"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Book your workspace")

    def test_booking_can_be_created(self):
        response = self.client.post(reverse("booking_page"), {"employee_name": "Test Employee", "email": "test@example.com", "desk_number": "3", "week_start": "2027-01-04", "notes": ""})
        self.assertRedirects(response, reverse("booking_page"))
        self.assertEqual(OfficeBooking.objects.count(), 1)

    def test_same_desk_cannot_be_booked_twice_for_same_week(self):
        OfficeBooking.objects.create(employee_name="First Employee", email="first@example.com", desk_number=3, week_start=date(2027, 1, 4))
        response = self.client.post(reverse("booking_page"), {"employee_name": "Second Employee", "email": "second@example.com", "desk_number": "3", "week_start": "2027-01-04", "notes": ""})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(OfficeBooking.objects.count(), 1)

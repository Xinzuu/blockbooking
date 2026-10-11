from django.core.exceptions import ValidationError
from django.db import models

class OfficeBooking(models.Model):
    employee_name = models.CharField(max_length=120)
    email = models.EmailField()
    desk_number = models.PositiveSmallIntegerField(default=1)
    week_start = models.DateField(help_text="Choose the Monday of the booking week")
    notes = models.CharField(max_length=250, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["week_start", "desk_number"]
        constraints = [models.UniqueConstraint(fields=["desk_number", "week_start"], name="unique_desk_per_week")]

    def clean(self):
        if self.week_start and self.week_start.weekday() != 0:
            raise ValidationError({"week_start": "Please select a Monday."})
        if self.desk_number < 1 or self.desk_number > 20:
            raise ValidationError({"desk_number": "Choose a desk between 1 and 20."})

    def __str__(self):
        return f"{self.employee_name} - Desk {self.desk_number} - {self.week_start}"

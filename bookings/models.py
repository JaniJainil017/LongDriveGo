from django.conf import settings
from django.db import models


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="bookings")
    car = models.ForeignKey("cars.Car", on_delete=models.PROTECT, related_name="bookings")
    pickup_hub = models.ForeignKey("hubs.Hub", on_delete=models.PROTECT, related_name="pickup_bookings")
    return_hub = models.ForeignKey("hubs.Hub", on_delete=models.PROTECT, related_name="return_bookings")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_bookings"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Booking #{self.pk} — {self.user}"

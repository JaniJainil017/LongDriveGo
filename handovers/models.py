from django.conf import settings
from django.db import models


class Handover(models.Model):
    class Kind(models.TextChoices):
        PICKUP = "pickup", "Pickup"
        RETURN = "return", "Return"

    booking = models.ForeignKey("bookings.Booking", on_delete=models.CASCADE, related_name="handovers")
    kind = models.CharField(max_length=10, choices=Kind.choices)
    handled_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="handovers")
    odometer_km = models.PositiveIntegerField()
    fuel_percent = models.PositiveSmallIntegerField()
    notes = models.TextField(blank=True)
    completed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_handovers"
        constraints = [models.UniqueConstraint(fields=["booking", "kind"], name="unique_booking_handover_kind")]
        ordering = ["completed_at"]

    def __str__(self):
        return f"{self.get_kind_display()} handover for booking #{self.booking_id}"

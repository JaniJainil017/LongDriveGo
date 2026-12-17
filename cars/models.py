from django.db import models


class Car(models.Model):
    class Availability(models.TextChoices):
        AVAILABLE = "available", "Available"
        RENTED = "rented", "Rented"
        MAINTENANCE = "maintenance", "Maintenance"

    make = models.CharField(max_length=80)
    model = models.CharField(max_length=80)
    year = models.PositiveSmallIntegerField()
    registration_number = models.CharField(max_length=20, unique=True)
    seats = models.PositiveSmallIntegerField(default=5)
    daily_rate = models.DecimalField(max_digits=10, decimal_places=2)
    availability = models.CharField(max_length=20, choices=Availability.choices, default=Availability.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_cars"
        ordering = ["make", "model"]

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"

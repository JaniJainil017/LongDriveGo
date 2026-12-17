from django.db import models


class Hub(models.Model):
    name = models.CharField(max_length=120)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "web_hubs"
        ordering = ["city", "name"]

    def __str__(self):
        return f"{self.name} ({self.city})"

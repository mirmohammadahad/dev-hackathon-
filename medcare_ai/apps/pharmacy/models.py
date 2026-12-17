from django.conf import settings
from django.db import models


class Medicine(models.Model):
    name = models.CharField(max_length=120)
    generic_name = models.CharField(max_length=120, blank=True)
    category = models.CharField(max_length=60)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.CharField(max_length=250, blank=True)
    in_stock = models.BooleanField(default=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="orders")
    items = models.TextField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    address = models.TextField()
    status = models.CharField(max_length=20, default="Placed")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]


class Reminder(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reminders")
    medicine_name = models.CharField(max_length=120)
    dose = models.CharField(max_length=60, blank=True)
    time = models.TimeField()
    notes = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["time"]
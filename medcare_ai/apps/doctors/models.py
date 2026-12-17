from django.conf import settings
from django.db import models


class Doctor(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True,
                                on_delete=models.SET_NULL, related_name="doctor_profile")
    name = models.CharField(max_length=100)
    speciality = models.CharField(max_length=80)
    hospital = models.CharField(max_length=150)
    city = models.CharField(max_length=60, default="Dhaka")
    fee = models.PositiveIntegerField(default=500)
    experience_years = models.PositiveIntegerField(default=5)
    rating = models.FloatField(default=4.5)
    available_days = models.CharField(max_length=60, default="Sat - Thu")
    bio = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} ({self.speciality})"
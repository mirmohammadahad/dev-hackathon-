from django.conf import settings
from django.db import models


class SOSContact(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sos_contacts")
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=20)
    relation = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"


class SOSAlert(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sos_alerts")
    emergency_type = models.CharField(max_length=100)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
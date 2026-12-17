from django.conf import settings
from django.db import models
from django.utils import timezone


class HealthRecord(models.Model):
    CATEGORY_CHOICES = [
        ("report", "Lab Report"),
        ("prescription", "Prescription"),
        ("xray", "X-Ray / Scan"),
        ("vaccine", "Vaccination"),
        ("other", "Other"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="records")
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=15, choices=CATEGORY_CHOICES, default="report")
    file = models.FileField(upload_to="records/")
    record_date = models.DateField(default=timezone.localdate)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-record_date", "-created_at"]

    def __str__(self):
        return self.title
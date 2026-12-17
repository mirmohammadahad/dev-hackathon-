from django.conf import settings
from django.db import models
from django.utils import timezone


class HealthMetric(models.Model):
    METRIC_CHOICES = [
        ("bp", "Blood Pressure"),
        ("sugar", "Blood Sugar"),
        ("weight", "Weight"),
        ("heart_rate", "Heart Rate"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="metrics")
    metric = models.CharField(max_length=15, choices=METRIC_CHOICES)
    value = models.FloatField()
    value2 = models.FloatField(null=True, blank=True)
    note = models.CharField(max_length=150, blank=True)
    recorded_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-recorded_at"]

    def display_value(self):
        if self.metric == "bp" and self.value2 is not None:
            return f"{self.value:g}/{self.value2:g}"
        return f"{self.value:g}"
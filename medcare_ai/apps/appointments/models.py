import uuid

from django.conf import settings
from django.db import models


class Appointment(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("cancelled", "Cancelled"),
        ("completed", "Completed"),
    ]
    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="appointments")
    doctor = models.ForeignKey("doctors.Doctor", on_delete=models.CASCADE, related_name="appointments")
    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="pending")
    meeting_code = models.CharField(max_length=40, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-time"]

    def save(self, *args, **kwargs):
        if not self.meeting_code:
            self.meeting_code = "MedCareAI-" + uuid.uuid4().hex[:12]
        super().save(*args, **kwargs)

    @property
    def meeting_link(self):
        return f"https://meet.jit.si/{self.meeting_code}"

    def __str__(self):
        return f"{self.patient} -> {self.doctor} on {self.date}"
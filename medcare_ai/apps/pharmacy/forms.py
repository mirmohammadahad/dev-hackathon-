from django import forms
from .models import Reminder


class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ["medicine_name", "dose", "time", "notes"]
        widgets = {"time": forms.TimeInput(attrs={"type": "time"})}
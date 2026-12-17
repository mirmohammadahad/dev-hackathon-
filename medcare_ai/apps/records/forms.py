from django import forms
from .models import HealthRecord


class RecordForm(forms.ModelForm):
    class Meta:
        model = HealthRecord
        fields = ["title", "category", "file", "record_date", "notes"]
        widgets = {
            "record_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 2}),
        }
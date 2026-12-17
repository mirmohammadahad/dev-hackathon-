from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("name", "speciality", "hospital", "fee", "user")
    search_fields = ("name", "speciality", "hospital")
from django.contrib import admin
from .models import SOSAlert, SOSContact

admin.site.register(SOSContact)
admin.site.register(SOSAlert)
from django.urls import path
from . import views

urlpatterns = [
    path("", views.explain, name="report-explainer"),
]
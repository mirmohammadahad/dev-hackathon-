from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.index, name="dashboard"),
    path("tracker/", views.tracker, name="tracker"),
    path("tracker/<int:pk>/delete/", views.tracker_delete, name="tracker-delete"),
]
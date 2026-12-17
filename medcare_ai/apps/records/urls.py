from django.urls import path
from . import views

urlpatterns = [
    path("", views.record_list, name="record-list"),
    path("<int:pk>/delete/", views.record_delete, name="record-delete"),
]
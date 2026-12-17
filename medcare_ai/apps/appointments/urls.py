from django.urls import path
from . import views

urlpatterns = [
    path("", views.appointment_list, name="appointment-list"),
    path("book/<int:doctor_id>/", views.book, name="appointment-book"),
    path("<int:pk>/<str:action>/", views.update_status, name="appointment-status"),
]
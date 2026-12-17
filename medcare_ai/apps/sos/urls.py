from django.urls import path
from . import views

urlpatterns = [
    path("", views.sos_home, name="sos-home"),
    path("contacts/add/", views.add_contact, name="sos-add-contact"),
    path("contacts/<int:pk>/delete/", views.delete_contact, name="sos-delete-contact"),
    path("api/alert/", views.api_alert, name="sos-alert"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.shop, name="pharmacy-shop"),
    path("add/<int:pk>/", views.add_to_cart, name="pharmacy-add"),
    path("remove/<int:pk>/", views.remove_from_cart, name="pharmacy-remove"),
    path("cart/", views.cart_view, name="pharmacy-cart"),
    path("checkout/", views.checkout, name="pharmacy-checkout"),
    path("reminders/", views.reminders, name="pharmacy-reminders"),
    path("reminders/<int:pk>/delete/", views.reminder_delete, name="pharmacy-reminder-delete"),
]
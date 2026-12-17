from django.urls import path
from . import views

urlpatterns = [
    path("", views.chat_page, name="assistant-chat"),
    path("api/chat/", views.ChatAPIView.as_view(), name="assistant-api"),
]

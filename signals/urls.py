from django.urls import path
from .views import home, SignalAPI

urlpatterns = [
    path("", home),
    path("api/signals/", SignalAPI.as_view()),
]

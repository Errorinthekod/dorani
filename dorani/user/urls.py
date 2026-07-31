from django.urls import path
# from .models import User
from . import views

urlpatterns = [
    path("user_profile/", views.user_profile_view, name = "user_profile"),
    path("user_rate/", views.user_rate, name = "user_rate")
]




from django.urls import path

from . import views

urlpatterns = [
    path('home/', views.home_view, name="home"),
    path('film_list/', views.film_view, name="film_list"),
    # path("filtered_films/", views.film_filter_view, name="filtered_films"),
    path("userprofile/", views.userprofile_view, name="userprofile"),
]


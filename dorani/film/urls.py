from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home_view, name="home"),
    path("film_list/", views.film_view, name = "film-list"),
    path("filtered_films/", views.film_filter_view, name = "filtered-Films"),
    path("moviegrid/", views.home_view, name="moviegrid"),
    path("celebritygrid/", views.celebritygrid, name = "celebritygrid002"),
    path("movielist/", views.movielist, name='movielist'),
]
from collections.abc import Mapping
from.models import Film
from.models import Genre

from django.shortcuts import render

# Create your views here.

def home_view(request):
    return render(request, "index-2.html",
                  context=None)



# ORM - object Relation Mapping
def film_view(request):
    queryset = Film.objects.all()

    data = {"film": queryset}
    return render(request, "aquery.html",
                             context = data)




def film_filter_view(request):
    queryset = Film.objects.filter(country = "Южная Корея")

    data = {"film": queryset}
    return render(request, "filtered_films.html",
                            context=data)


def ganre_view(request):
    queryset = Genre.objects.all()
    data = {"genre"}

def celebritygrid(request):

    return render(request,
                                        "celebritygrid02.html",
                            context=None)



def movielist(request):

    return render(request,
                                        "movielist.html",
                            context=None)


def moviegrid(request):

    return render(request,
                  "moviegrid.html",
                            context=None)

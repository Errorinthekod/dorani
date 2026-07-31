from django.shortcuts import render
from .models import Film, Genre
# Create your views here.

def home_view(request):
    return render(request,
                  "index-2.html",
                  context= None)
        

# ORM - Object Relation Mapping
def film_view(request):
    queryset = Film.objects.all()

    data = {"film": queryset}
    return render(request,
                  "aquery.html",
                   context = data)

def film_filter_view(request):
    queryset = Film.objects.filter(country = "Korea")
    data = {"film": queryset}
    return render(request,
                  "filtered_films.html",
                  context=data)





def genre_view():
    pass
# git pull origin master
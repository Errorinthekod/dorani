from django.shortcuts import render

from .models import Film


# Create your views here.

def film(request):
    return render(request,
                  'index-2.html',
                  context= None)


# ORM - Object Relation Mapping
def film_view(request):
    queryset = Film.objects.all()

    data = {"film": queryset}
    return render(request, "aquery.html", context = data)


def userprofile_view(request):
    return render(request,
                  'userprofile.html',
                  context= None)


def home_view(request):
    return render(request,
                  'index-2.html',
                  context= None)

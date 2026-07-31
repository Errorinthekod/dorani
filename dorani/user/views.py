from django.shortcuts import render

# Create your views here.


def user_profile_view(request):
    return render(request, "userprofile.html", context=None)

def user_rate(request):
    return render(request, "userrate.html")
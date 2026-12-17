from django.shortcuts import render


def nearby(request):
    return render(request, "nearby/home.html")
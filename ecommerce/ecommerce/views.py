from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def about(request):
    context = {     }
    return render(request, "about.html", context)

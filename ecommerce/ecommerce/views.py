from django.shortcuts import render

def index(request):
    context = {
        "name":"Sean",
        "age":24
    }
    return render(request, "index.html", context)

def about(request):
    context = {
        "name":"Hillary",
        "is_Admin":False,
        
        "items":["item 1","item 2","item 3","item 4"]
    }
    return render(request, "about.html", context)

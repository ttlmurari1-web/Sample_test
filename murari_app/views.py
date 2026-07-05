
from django.shortcuts import render, redirect

def front(request):
    # Show the form
    return render(request, 'front.html')

def main(request):
    if request.method == "POST":
        name = request.POST.get("name")
        return redirect(f"/back/{name}/")
    # For GET requests, show the same form again
    return render(request, 'front.html')

def back(request, name):
    # Show the back page with the name
    return render(request, "back.html", {"name": name})


from django.shortcuts import render, redirect

def home(request):
    # Show the form
    return render(request, 'home.html')

def main(request):
    if request.method == "POST":
        name = request.POST.get("name")
        return redirect(f"/index/{name}/")

    return render(request, 'home.html')

def index(request, name):
    return render(request, "index.html", {"name": name})



from django.shortcuts import render
from django.http import HttpResponse
from .models import UserData

def main(request):
    if request.method == "POST":
        name = request.POST.get("name")
        password = request.POST.get("password")

        UserData.objects.create(
            name=name,
            password=password
        )

        return HttpResponse("WELCOME TO MURARI's PAGE!")

    return render(request, "home.html")
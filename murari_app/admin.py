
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

        return HttpResponse("Data saved successfully!")

    return render(request, "home.html")


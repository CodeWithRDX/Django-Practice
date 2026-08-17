from django.http import HttpResponse
from django.shortcuts import render

def Home(request):
    # return HttpResponse("Hello, World!")
    return render(request, 'index.html')

def About(request):
    return HttpResponse("This is the About page.")

def Contact(request):
    return HttpResponse("This is the Contact page.")

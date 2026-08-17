from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.

def home(request):
    return HttpResponse(f"<h1>Hello World</h1> <br/> <a href='/about/'>About</a><br/> <a href='/contact/'>Contact</a> <br/> <a href='/admin/'>Admin</a> <br/> <a href='/student/raushan'>Student</a>")

def about(request):
    return HttpResponse(f"<h1>About Page</h1> <br/> <a href='/'>Home</a><br/> <a href='/contact/'>Contact</a>")

def contact(request):
    return HttpResponse(f"<h1>Contact Page</h1> <br/> <a href='/'>Home</a><br/> <a href='/about/'>About</a>")

def student(request,name:str):
    return HttpResponse(f"<h1>Student Page</h1><br/> {name} <br/> <a href='/'>Home</a><br/> <a href='/about/'>About</a><br/> <a href='/contact/'>Contact</a>")
from django.shortcuts import render

from django.http import HttpResponse,JsonResponse

# Create your views here.

def home(request):
    return HttpResponse(f"<h1>Hello World</h1> <br/> <a href='/about/'>About</a><br/> <a href='/contact/'>Contact</a> <br/> <a href='/admin/'>Admin</a> <br/> <a href='/student/raushan'>Student</a>")

def about(request):
    return HttpResponse(f"<h1>About Page</h1> <br/> <a href='/'>Home</a><br/> <a href='/contact/'>Contact</a>")

def contact(request):
    return HttpResponse(f"<h1>Contact Page</h1> <br/> <a href='/'>Home</a><br/> <a href='/about/'>About</a>")

def student(request,name:str):
    return HttpResponse(f"<h1>Student Page</h1><br/> {name} <br/> <a href='/'>Home</a><br/> <a href='/about/'>About</a><br/> <a href='/contact/'>Contact</a>")

def check(request,num:int):
    res = "Even" if num%2==0 else "Odd"
    return HttpResponse(f"""<h1>Check Page</h1>
                            <h2>{num} is {res}</h2>
                            <a href='/'>Home</a><br/> 
                            <a href='/about/'>About</a><br/>
                            <a href='/contact/'>Contact</a>
                            """)

def adult(request,age:int):
    res = "Adult" if age>=18 else "Minor"

    return JsonResponse({"Result":res}) # For Json Response

    # return HttpResponse(f"""<h1>Adult Check Page</h1>
    #                         <h2>You are {res}</h2>
    #                         <a href='/'>Home</a><br/> 
    #                         <a href='/about/'>About</a><br/>
    #                         <a href='/contact/'>Contact</a>
    #                         """)

def query(request):
    name = request.GET.get('name')
    age = request.GET.get('age')
    return HttpResponse(f"<h1>Query Page</h1><br/> Name: {name} <br/> Age: {age} <br/> <a href='/'>Home</a><br/> <a href='/about/'>About</a><br/> <a href='/contact/'>Contact</a>")
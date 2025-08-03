from django.http import HttpResponse
from django.shortcuts import render 

def home(request):
    return HttpResponse("Welcome to Home Page")

def about(request):
    return HttpResponse("About Us Page")

def contact(request):
    return HttpResponse("Contact Us Page")
  
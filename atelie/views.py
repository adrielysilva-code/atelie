# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def login(request):
    return HttpResponse("login")

def inicio(request):
    return HttpResponse("inicio")

def produtos(request):
    return HttpResponse("produtos")
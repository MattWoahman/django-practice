from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("I am making a django app! Brendon cannot really help me :( reddit moment")
# Create your views here.

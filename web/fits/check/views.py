from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Check
import requests

# Create your views here.
def check(request):
    template = loader.get_template('index.html')
    return HttpResponse(template.render())

def check_tosa(request):
    template = loader.get_template('data.html')
    sr_data = Check.objects.all().values()
    context = {
        'srdata': sr_data,
    }
    return HttpResponse(template.render(context, request))

def details(request, id):
    templates = loader.get_template('details.html')
    sr_data = Check.objects.get(id=id)
    context = {
       'srdata': sr_data 
    }
    return HttpResponse(templates.render(context, request))

def main(request):
    template = loader.get_template("main.html")
    return HttpResponse(template.render())

def testing(request):
    template = loader.get_template("template.html")
    context = {
        'fruits': ['apple', 'banana', 'cherry']
    }
    return HttpResponse(template.render(context, request))

def get_tosa(request):
    template = loader.get_template("api_tosa.html")
    return HttpResponse(template.render())
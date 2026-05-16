from django.shortcuts import render

# Create your views here.
# apps/ads/views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("ADS WORKING")

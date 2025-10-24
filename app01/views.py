import os

from django.http import HttpResponse
from django.shortcuts import render, redirect


# Create your views here.static/bootstrap-admin/index
def base(request):
    print(os.path)
    return  render(request,'')


def index(request):
    print(os.path)
    return  render(request,'user_update.html')

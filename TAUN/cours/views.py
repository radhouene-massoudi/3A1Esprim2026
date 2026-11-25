from django.shortcuts import render
from django.http import Httpresponse
# Create your views here.
def showMsg(request):
    return Httpresponse('<h1>bonjour à tous</h1>')
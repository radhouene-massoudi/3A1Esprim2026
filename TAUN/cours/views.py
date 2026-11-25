from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def showMsg(request):
    return HttpResponse('<h1>bonjour à tous</h1>')
def getCourses(request):
    return render(request,'msg.html')
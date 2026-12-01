from django.shortcuts import render
from django.http import HttpResponse
from .models import cours
# Create your views here.
def showMsg(request):
    return HttpResponse('<h1>bonjour à tous</h1>')
def getCourses(request):
    klass='3a1'
    courses=cours.objects.all
    return render(request,'cours/courses.html',{'t':klass,'cs':courses})
def getCourseById(request,id):
    c=cours.objects.get(id=id)
    return render(request,'cours/detail.html',{'c':c})
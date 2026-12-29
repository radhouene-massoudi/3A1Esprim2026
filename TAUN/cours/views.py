from django.shortcuts import render,redirect
from django.http import Http404
from django.http import HttpResponse
from .models import cours
from .form import coursForms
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
def addCourses(request):
    f=coursForms(request.POST)
    if f.is_valid():
        f.save()
        f=coursForms()
        return redirect(getCourses)
    return render(request,'cours/add.html',{'form':f})
def removeCourse(request,t):
  #  c=cours.get_object_or_404(cours,id=t)
  c=cours.objects.get(id=t)
  c.delete()
  return redirect(getCourses)
def removeCourse2(request, t):
    try:
        c = cours.objects.get(id=t)
    except cours.DoesNotExist:
        return render(request, '404.html')
        
    c.delete()
    return redirect(getCourses)
def updateCourse(request,t):
    c=cours.objects.get(id=t)
   # f=coursForms()
    f=coursForms(request.POST,instance=c)
    if f.is_valid():
        f.save()
        f=coursForms()
        return redirect(getCourses)
    else :
     f=coursForms(instance=c)
    return render(request,'cours/add.html',{'form':f})
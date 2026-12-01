from django.urls import path,include
from . import views

urlpatterns = [

    path('msg',views.showMsg),
    path('',views.getCourses),
    path('detail/<int:id>',views.getCourseById,name="e")
]

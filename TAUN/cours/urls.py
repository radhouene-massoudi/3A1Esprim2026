from django.urls import path,include
from . import views

urlpatterns = [

    path('msg',views.showMsg),
    path('',views.getCourses),
     path('add',views.addCourses,name='add'),
     path('remove/<int:t>',views.removeCourse,name="remove"),
    path('detail/<int:id>',views.getCourseById,name="e")
]

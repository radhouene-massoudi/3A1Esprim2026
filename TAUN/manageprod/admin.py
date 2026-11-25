from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(Product)
class adminm(admin.ModelAdmin):
    list_display=('name',)
    
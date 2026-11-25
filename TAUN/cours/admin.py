from django.contrib import admin
from .models import cours
# Register your models here.
@admin.register(cours)
class AdminCours(admin.ModelAdmin):
    list_display=('description','isActive','id')
    search_fields=('id',)
    ordering=('-id',)
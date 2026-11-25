from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Teacher(User):
    mat=models.CharField(max_length=50)
    class  Meta:
        db_table = 't'
        managed = True
        verbose_name = 't'
        verbose_name_plural = 'ts'
    def __str__(self):
        return self.mat

from django.db import models

# Create your models here.
class Student(models.Model):
    cin=models.CharField(primary_key=True, max_length=20)
   
    class Meta:
        db_table = 'st'
        managed = True
        verbose_name = 'st'
        verbose_name_plural = 'sts'
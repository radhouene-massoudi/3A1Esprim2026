from django.db import models

# Create your models here.
class cours(models.Model):
    name=models.CharField(max_length=50)
    description=models.TextField()
    isActive=models.BooleanField(default=True,db_column='status')
    createdAt=models.DateTimeField(auto_now_add=True,blank=True,null=True)
    cours_T=models.ForeignKey('teacher.Teacher',on_delete=models.CASCADE)
    class Meta:
        db_table = 'c'
        managed = True
        verbose_name = 'courses'
        verbose_name_plural = 'coursesssssss'
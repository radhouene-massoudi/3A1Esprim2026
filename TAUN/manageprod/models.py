from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=17)
    discreption=models.TextField()
    price=models.DecimalField(max_digits=3,decimal_places=2)
    cat=models.ForeignKey('categories',verbose_name='categories',db_column='categorie',on_delete=models.CASCADE,null=True,blank=True)
class categories(models.Model):
    ref=models.CharField(max_length=50,primary_key=True)
    name=models.CharField(max_length=17)
    

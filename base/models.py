from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    pname = models.CharField(max_length=100)
    pdesc = models.CharField(max_length=250)
    price = models.IntegerField()
    pcategory = models.CharField(max_length=100)
    trending = models.BooleanField(default=False)
    offer = models.BooleanField(default=False)
    pimage = models.ImageField(upload_to='uploads/', default='default.jpg')

    def __str__(self):
        return self.pname
    
    
class CartModel(models.Model):
    pname = models.CharField(max_length=100)
    price = models.IntegerField()
    pcategory = models.CharField(max_length=100)
    quantity = models.IntegerField()
    totalprice = models.IntegerField()
    host = models.ForeignKey(User, on_delete=models.CASCADE)
   
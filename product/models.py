from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField()
    price=models.IntegerField(default=0)
    stock=models.IntegerField(default=0)
    
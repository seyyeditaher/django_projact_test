from django.db import models
from product.models import Product

class Account(models.Model):
    username = models.CharField(unique=True,max_length=25)
    email = models.EmailField(max_length=254 , unique=True)
    phone_number = models.CharField(max_length=15, unique=True, null=False, blank=False, is_verified = True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.username
    
class Profile(models.Model):
    account=models.OneToOneField(Account)
    products=models.ForeignKey(Product) 
    
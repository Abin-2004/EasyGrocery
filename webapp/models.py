from django.db import models

# Create your models here.

class ContactDb(models.Model):
    Name = models.CharField(max_length=100,unique=True)
    Email = models.EmailField(null=True,blank=True)
    Message = models.TextField(null=True,blank=True)
class RegistrationDb(models.Model):
    name = models.CharField(max_length=100,null=True,blank=True)
    email = models.EmailField(null=True,blank=True)
    password = models.CharField(max_length=100,null=True,blank=True)
    confirm_password = models.CharField(max_length=100,null=True,blank=True)
class CartDb(models.Model):
    Username = models.CharField(max_length=100,null=True,blank=True)
    ProductName = models.CharField(max_length=100,null=True,blank=True)
    Quantity = models.IntegerField(null=True,blank=True)
    Price = models.IntegerField(null=True,blank=True)
    TotalPrice = models.IntegerField(null=True,blank=True)
    ProductImage = models.ImageField( upload_to="Cart_Image",null=True,blank=True)
class OrderDb(models.Model):
    First_Name = models.CharField(max_length=100, null=True, blank=True)
    Last_Name = models.CharField(max_length=100, null=True, blank=True)
    Phone = models.CharField(max_length=100, null=True, blank=True)
    Email = models.EmailField(max_length=100, null=True, blank=True)
    Address = models.CharField(max_length=200, null=True, blank=True)
    Location = models.CharField(max_length=100, null=True, blank=True)
    State = models.CharField(max_length=100, null=True, blank=True)
    Pincode = models.CharField(max_length=100, null=True, blank=True)
    TotalPrice = models.IntegerField(null=True, blank=True)

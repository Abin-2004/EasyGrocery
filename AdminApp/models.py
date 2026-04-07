from django.db import models

# Create your models here.
class CategoryDb(models.Model):
    category_name = models.CharField(max_length=100,unique=True)
    description = models.TextField()
    category_image=models.ImageField(upload_to='categories/')
    def __str__(self):
        return self.category_name

class ProductDb(models.Model):
    Product_Name = models.CharField(max_length=100,unique=True)
    Category_Name=models.CharField(max_length=100)
    Price=models.IntegerField()
    Description = models.TextField()
    Product_Image=models.ImageField(upload_to='products/')

    def __str__(self):
        return self.Product_Name


from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Category(models.Model):
    category_id=models.IntegerField()
    category_name=models.CharField(max_length=200)
    category_img=models.ImageField()

    def __str__(self):
        return self.category_name

class Product(models.Model):
    product_id=models.IntegerField()
    product_name=models.CharField(max_length=200)
    product_img=models.ImageField()
    product_category=models.ForeignKey(Category,on_delete=models.CASCADE)
    product_price=models.IntegerField()
    product_desc=models.CharField(max_length=200)

class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateField()

class Cart_item(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    pro=models.ForeignKey(Product,on_delete=models.CASCADE)
    item_price=models.IntegerField()
    quantity=models.IntegerField()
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
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=20, default="active") 
    # active, ordered, abandoned

    def __str__(self):
        return f"Cart #{self.id} - {self.user.username}"

    @property
    def total(self):
        return sum(item.subtotal for item in self.cart_items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name="cart_items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)  # store price at time of adding

    def __str__(self):
        return f"{self.product.name} ({self.quantity})"

    @property
    def subtotal(self):
        return self.quantity * self.price
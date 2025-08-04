from django.db import models

class Category(models.Model):
    name=models.CharField(max_length=100, unique=True)
    description=models.TextField(blank=True)
    image_url=models.URLField(max_length=500,blank=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
class Products(models.Model):
    name=models.CharField(max_length=150)
    description=models.TextField(blank=True)
    price=models.DecimalField(max_digits=10, decimal_places=2)
    quantity=models.PositiveIntegerField()
    image_url=models.URLField(max_length=500, blank=True)
    category=models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products")

    def __str__(self):
        return self.name
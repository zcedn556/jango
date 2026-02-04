from django.db import models

# Create your models here.

class Size(models.Model):
    name = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Item(models.Model):
    photo = models.ImageField(upload_to='items/', blank=True, null=True)
    name = models.CharField(max_length=100)
    description = models.CharField(max_length=250)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    sizes = models.ManyToManyField('Size')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Name: {self.name}, Price: {self.price}"



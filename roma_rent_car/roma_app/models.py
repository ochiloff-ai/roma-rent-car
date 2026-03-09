from django.db import models

# Create your models here.
from django.db import models

class Car(models.Model):
    CATEGORY_CHOICES = (
        ('economy', 'Economy'),
        ('suv', 'SUV'),
        ('luxury', 'Luxury'),
        ('electric', 'Electric'),
    )

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price_per_day = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='cars/')
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name
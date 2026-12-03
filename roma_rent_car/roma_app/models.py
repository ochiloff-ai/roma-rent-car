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
    image = models.ImageField(upload_to='cars/', blank=True)
    image_url = models.URLField(max_length=500, blank=True)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def get_image(self):
        # uploaded image first, then the link, otherwise nothing
        if self.image:
            return self.image.url
        return self.image_url


class Booking(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='bookings')
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    start_date = models.DateField()
    end_date = models.DateField()
    total_price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} - {self.car.name} ({self.start_date} - {self.end_date})'

    def days(self):
        return (self.end_date - self.start_date).days

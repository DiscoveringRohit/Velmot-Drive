from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class ClientMessage(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField()
    message = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        db_table = 'myapp_clint_message'
        verbose_name = "Client Message"
        verbose_name_plural = "Client Messages"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.status}) - {self.email}"


# Alias for backward compatibility
clint_message = ClientMessage


class CarListing(models.Model):
    CONDITION_CHOICES = [
        ('New', 'New Car'),
        ('Used', 'Old/Used Car'),
    ]
    FUEL_CHOICES = [
        ('Petrol', 'Petrol'),
        ('Diesel', 'Diesel'),
        ('EV', 'Electric (EV)'),
        ('CNG', 'CNG'),
        ('Hybrid', 'Hybrid'),
    ]
    TRANSMISSION_CHOICES = [
        ('Manual', 'Manual'),
        ('Automatic', 'Automatic'),
    ]

    condition = models.CharField(max_length=10, choices=CONDITION_CHOICES, default='New')
    car_name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100, blank=True, default='')
    fuel_type = models.CharField(max_length=20, choices=FUEL_CHOICES, default='Petrol')
    transmission = models.CharField(max_length=20, choices=TRANSMISSION_CHOICES, default='Manual')
    seats = models.IntegerField(default=5)
    price = models.DecimalField(max_digits=12, decimal_places=2, help_text="Price in INR")
    price_range_location = models.TextField(blank=True, default='', help_text="Location-wise price breakdown")
    location = models.CharField(max_length=100, default='All Cities')
    distance_run = models.IntegerField(null=True, blank=True, help_text="Distance run in KM (for Old cars)")
    manufacture_year = models.IntegerField(default=2024)
    color = models.CharField(max_length=50, blank=True, default='')
    engine_capacity = models.CharField(max_length=100, blank=True, default='')
    description = models.TextField(blank=True, default='')
    image_url = models.CharField(max_length=500, blank=True, default='')
    image = models.FileField(upload_to='cars/', blank=True, null=True, help_text="Upload car photo")
    is_available = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='car_listings')
    created_at = models.DateTimeField(default=timezone.now)

    @property
    def get_photo_url(self):
        if self.image and hasattr(self.image, 'url'):
            return self.image.url
        elif self.image_url:
            return self.image_url
        return ''


    class Meta:
        verbose_name = "Car Listing"
        verbose_name_plural = "Car Listings"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.car_name} ({self.condition} - {self.fuel_type})"
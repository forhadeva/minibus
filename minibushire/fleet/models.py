from django.db import models

class Vehicle(models.Model):
    VEHICLE_TYPES = [
        ('minibus', 'Executive Minibus'),
        ('mpv', 'Luxury MPV VIP'),
        ('coach', 'Premium Tour Coach'),
    ]
    STATUS_CHOICES = [
        ('available', 'AVAILABLE'),
        ('booked', 'BOOKED'),
        ('maintenance', 'MAINTENANCE'),
    ]
    
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=VEHICLE_TYPES)
    capacity = models.CharField(max_length=50)
    luggage = models.CharField(max_length=50)
    features = models.TextField()
    image_path = models.CharField(max_length=255, help_text="e.g. images/minibus.jpeg")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    
    def __str__(self):
        return f"{self.name} ({self.get_type_display()})"

class QuoteRequest(models.Model):
    TRIP_TYPES = [
        ('one-way', 'One Way'),
        ('return', 'Return'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('replied', 'Replied'),
        ('completed', 'Completed'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=20)
    pickup = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    pickup_date = models.DateField()
    pickup_time = models.TimeField()
    passengers = models.IntegerField()
    vehicle_type = models.CharField(max_length=20, choices=Vehicle.VEHICLE_TYPES)
    trip_type = models.CharField(max_length=20, choices=TRIP_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Quote from {self.pickup} to {self.destination}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, null=True, blank=True)
    subject = models.CharField(max_length=255)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Message from {self.name}: {self.subject}"

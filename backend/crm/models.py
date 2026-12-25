from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('agent', 'Agent'),
        ('buyer', 'Buyer'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='buyer')

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Property(models.Model):
    agent = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    bedrooms = models.IntegerField(default=2)
    location = models.CharField(max_length=150)
    amenities = models.TextField(help_text="Comma-separated amenities, e.g. Parking, Gym, Metro")
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.location}"

class Lead(models.Model):
    STATUS_CHOICES = (
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('closed', 'Closed'),
    )
    agent = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leads')
    property = models.ForeignKey(Property, on_delete=models.SET_NULL, null=True, blank=True)
    buyer_name = models.CharField(max_length=120)
    buyer_email = models.EmailField()
    inquiry_text = models.TextField()
    ai_score = models.CharField(max_length=20, blank=True)  # Hot, Warm, Cold
    ai_summary = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.buyer_name} ({self.ai_score or 'Unscored'})"

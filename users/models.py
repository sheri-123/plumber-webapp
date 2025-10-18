from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Extra fields agar chahte ho
    role = models.CharField(max_length=20, choices=[
        ('homeowner', 'Homeowner'),
        ('plumber', 'Plumber'),
        ('seller', 'Seller'),
        ('admin', 'Admin'),
    ], default='homeowner')

    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username

from django.db import models
from django.contrib.auth.models import User

from django.db import models

class Room(models.Model):
    ROOM_TYPES = [
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Deluxe', 'Deluxe'),
        ('Suite', 'Suite'),
    ]

    name = models.CharField(max_length=100, default="Standard Room")
    room_type = models.CharField(max_length=10, choices=ROOM_TYPES)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    capacity = models.IntegerField(default=2)
    description = models.TextField(blank=True)

    image_url = models.URLField(blank=True)

    is_available = models.BooleanField(default=True)


    def __str__(self):
        return self.name


class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.user.username + " - Room " 
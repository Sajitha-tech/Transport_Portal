from django.db import models

from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    phone=models.CharField(max_length=12,unique=True)


class Complaint(models.Model):

    COMPLAINT_TYPES = [
        ("Bus Delay", "Bus Delay"),
        ("Overcrowding", "Overcrowding"),
        ("Driver Behavior", "Driver Behavior"),
        ("Conductor Behavior", "Conductor Behavior"),
        ("Cleanliness", "Cleanliness"),
        ("Damaged Seat", "Damaged Seat"),
        ("Route Problem", "Route Problem"),
    ]

    PRIORITY_CHOICES = [
        ("Low", "Low"),
        ("Medium", "Medium"),
        ("High", "High"),
        ("Critical", "Critical"),
    ]

    STATUS_CHOICES = [
        ("Reported", "Reported"),
        ("Reviewing", "Reviewing"),
        ("Investigating", "Investigating"),
        ("Resolved", "Resolved"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    complaint_type = models.CharField(
        max_length=50,
        choices=COMPLAINT_TYPES
    )
    bus_number = models.CharField(max_length=20)
    route = models.CharField(max_length=200)

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="Medium"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Reported"
    )

    reported_date = models.DateTimeField(auto_now_add=True)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="complaints"
    )

    def __str__(self):
        return self.title
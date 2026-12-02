from django.db import models
from django.contrib.auth.models import User


class Trip(models.Model):
    destination = models.CharField(max_length=100)
    start_date = models.DateField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        db_table = "trips"
        ordering = ["start_date"]

    def __str__(self):
        return self.destination


class Activity(models.Model):
    name = models.CharField(max_length=100)
    is_done = models.BooleanField(default=False)
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE)

    class Meta:
        db_table = "activities"
        ordering = ["name"]

    def __str__(self):
        return self.name

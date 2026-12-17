from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    def __str__(self):
        return f"{self.id}:{self.username}:{self.email}"
    
class Concert(models.Model):
    name = models.CharField(max_length=100)
    datetime = models.DateTimeField()
    place = models.CharField(max_length=100)
    ticket_price = models.DecimalField()
    

class Seat(models.Model):
    row = models.IntegerField()
    column = models.IntegerField()
    concert = models.ForeignKey(Concert, on_delete=models.CASCADE, related_name='seats')
    seat_price = models.DecimalField()
    
    class Meta:
        constraints = [models.UniqueConstraint(
            fields = ["row", "column", 'concert'],
            name = "unique_row_column_concert"
        )]
    
    
class Reservation(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='reservations')
    timer = models.TimeField()
    seat = models.ForeignKey(Seat, on_delete= models.PROTECT, related_name="reservations")
    
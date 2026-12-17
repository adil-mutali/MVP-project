from django.contrib import admin
from .models import Reservation, User, Concert, Seat

# Register your models here.
admin.site.register(Reservation)
admin.site.register(Seat)
admin.site.register(User)
admin.site.register(Concert)
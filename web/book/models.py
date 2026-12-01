
from django.db import models


class Zomato(models.Model):
    phonenumber = models.CharField(max_length=15)
    date = models.DateField()
    paymenttype = models.CharField(max_length=50)
    foodtypes = models.CharField(max_length=100)
    restaurantname = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    location = models.CharField(max_length=100)

    def __str__(self):
        return str(self.phonenumber)
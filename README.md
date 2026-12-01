# Ex02 Django ORM Web Application
# Date:29.11.26
# AIM
To develop a Django application to store and retrieve data from a bank loan database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 cars

# PROGRAM

```
admin.py

from django.contrib import admin
from .models import Zomato


class ZomatoAdmin(admin.ModelAdmin):
    list_display = (
        'phonenumber',
        'date',
        'paymenttype',
        'foodtypes',
        'restaurantname',
        'address',
        'location',
    )


admin.site.register(Zomato, ZomatoAdmin)
```
```
modeles.py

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
```
# OUTPUT

![alt text](image-1.png)
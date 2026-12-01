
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

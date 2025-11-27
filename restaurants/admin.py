from django.contrib import admin
from .models import *

# Register models here
admin.site.register(Metadata)
admin.site.register(Location)
admin.site.register(Cuisine)
admin.site.register(Restaurant)
admin.site.register(Dish)

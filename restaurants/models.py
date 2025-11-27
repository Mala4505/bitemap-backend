from django.db import models

class Metadata(models.Model):
    key = models.CharField(max_length=255)  # Attribute name (e.g., 'is_vegetarian', 'is_spicy')
    value = models.CharField(max_length=255)  # Value of the attribute (e.g., 'True', 'Mild')
    category = models.CharField(
        max_length=20, choices=[("dish", "Dish"), ("restaurant", "Restaurant")]
    )  # Specifies if metadata applies to a dish or restaurant

    def __str__(self):
        return f"{self.category.capitalize()} Metadata - {self.key}: {self.value}"


class Location(models.Model):
    location = models.CharField(max_length=100)  # Stores the city name as "location"

    def __str__(self):
        return self.location
    


class Cuisine(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Unique name of the cuisine (e.g., 'Italian', 'Chinese')

    def __str__(self):
        return self.name


class Restaurant(models.Model):
    name = models.CharField(max_length=255)  # Name of the restaurant
    location = models.ForeignKey('Location', on_delete=models.SET_NULL, blank=True, null=True, related_name='restaurants')  # Links to Location table
    cuisines = models.ManyToManyField('Cuisine', blank=True, related_name='restaurants')  # Many-to-Many link to Cuisine table    best_dishes = models.ManyToManyField('Dish', blank=True, related_name='featured_in')  # Links to multiple best dishes
    average_rating = models.FloatField(default=0.0)
    price_range = models.CharField(max_length=10, blank=True, null=True)
    total_reviews = models.IntegerField(default=0)
    metadata = models.ManyToManyField('Metadata', related_name='restaurants')  # Links to Metadata

    def __str__(self):
        return f"{self.name} ({self.location})"


class Dish(models.Model):
    restaurant = models.ForeignKey('Restaurant', on_delete=models.CASCADE, related_name='dishes')  # Links to Restaurant by ID
    name = models.CharField(max_length=255)  # Name of the dish
    price = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)  # Price of the dish
    average_rating = models.FloatField(default=0.0)  # Calculated rating
    metadata = models.ManyToManyField('Metadata', related_name='dishes')  # Link metadata by ID

    def __str__(self):
        return self.name


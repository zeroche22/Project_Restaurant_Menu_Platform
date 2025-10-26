from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()

class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    cuisine = models.CharField(max_length=100)
    contact = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Dish(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='dishes'
    )
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=100, default='Uncategorized')
    description = models.TextField(blank=True)
    ingredients = models.TextField(blank=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"


class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE, related_name='favorites')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='favorites')


    class Meta:
        unique_together = ('user', 'dish')

    def __str__(self):
        return f"{self.user.username} ❤️ {self.dish.name} ({self.restaurant.name})"

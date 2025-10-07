from django.db import models


class User(models.Model):
    name = models.CharField(max_length=100)
    ROLE_CHOICES = [
        ('customer','Клієнт'),
        ('restaurant_admin', 'Адмін_ресторану'),
        ('super admin', 'Супер_адмін')
    ]
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='customer'
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"

class Restaurant(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    cuisine = models.CharField(max_length=100)
    contact = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Category(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='categories'
    )
    name = models.CharField(max_length=100)

    class Meta:
        unique_together = ['restaurant', 'name']

    def __str__(self):
        return f"{self.restaurant.name} - {self.name}"


class Dish(models.Model):
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='dishes'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='dishes'
    )
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    ingredients = models.TextField(blank=True)
    price = models.DecimalField(decimal_places=2, max_digits=10)

    def __str__(self):
        return f"{self.name} - {self.restaurant.name}"


class FavoriteRestaurant(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favorite_restaurants'
    )
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='favorited_by_users'
    )

    class Meta:
        unique_together = ['user', 'restaurant']

    def __str__(self):
        return f"{self.user.username} - {self.restaurant.name}"


class FavoriteDish(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favorite_dishes'
    )
    dish = models.ForeignKey(
        Dish,
        on_delete=models.CASCADE,
        related_name='favorited_by_users'
    )

    class Meta:
        unique_together = ['user', 'dish']

    def __str__(self):
        return f"{self.user.username} - {self.dish.name}"
from rest_framework import serializers
from api.models import  Restaurant, Dish, Favorite


class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'

class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = '__all__'

class FavoriteSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    dish = serializers.PrimaryKeyRelatedField(
        queryset=Dish.objects.all()
    )
    restaurant = serializers.PrimaryKeyRelatedField(
        queryset=Restaurant.objects.all()
    )

    class Meta:
        model = Favorite
        fields = ['id', 'user', 'dish', 'restaurant']

    def to_representation(self, instance):
        representation = super().to_representation(instance)
        representation['dish'] = DishSerializer(instance.dish).data
        representation['restaurant'] = RestaurantSerializer(instance.restaurant).data
        return representation


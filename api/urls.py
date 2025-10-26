from django.urls import path
from api.views import RestaurantV, RestaurantDetailV, DishV, DishDetailV, FavoriteV, FavoriteDetailV

urlpatterns = [
    path('restaurants/', RestaurantV.as_view(), name='restaurant-list'),
    path('restaurants/<int:pk>/', RestaurantDetailV.as_view(), name='restaurant-detail'),

    path('dishes/', DishV.as_view(), name='dish-list'),
    path('dishes/<int:pk>/', DishDetailV.as_view(), name='dish-detail'),

    path('favorite/', FavoriteV.as_view(), name='favorite-dish-list'),
    path('favorite/<int:pk>/', FavoriteDetailV.as_view(), name='favorite-dish-detail'),
]

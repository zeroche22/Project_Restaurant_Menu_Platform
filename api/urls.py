from django.urls import path
from .views import RestaurantV, RestaurantDetailV, CategoryV, CategoryDetailV, DishV, DishDetailV, FavoriteRestaurantV, FavoriteRestaurantDetailV, FavoriteDishV, FavoriteDishDetailV

urlpatterns = [
    path('restaurants/', RestaurantV.as_view(), name='restaurant-list'),
    path('restaurants/<int:pk>/', RestaurantDetailV.as_view(), name='restaurant-detail'),

    path('categories/', CategoryV.as_view(), name='category-list'),
    path('categories/<int:pk>/', CategoryDetailV.as_view(), name='category-detail'),

    path('dishes/', DishV.as_view(), name='dish-list'),
    path('dishes/<int:pk>/', DishDetailV.as_view(), name='dish-detail'),

    path('favorites/restaurants/', FavoriteRestaurantV.as_view(), name='favorite-restaurant-list'),#will be redone
    path('favorites/restaurants/<int:pk>/', FavoriteRestaurantDetailV.as_view(), name='favorite-restaurant-detail'),#will be redone

    path('favorites/dishes/', FavoriteDishV.as_view(), name='favorite-dish-list'), #will be redone
    path('favorites/dishes/<int:pk>/', FavoriteDishDetailV.as_view(), name='favorite-dish-detail'),#will be redone
]

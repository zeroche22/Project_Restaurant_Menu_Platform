from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Restaurant, Category, Dish, FavoriteRestaurant, FavoriteDish
from .serializers import RestaurantSerializer, CategorySerializer, DishSerializer, FavoriteRestaurantSerializer, FavoriteDishSerializer


class RestaurantV(APIView):
    def get(self, request):
        restaurants = Restaurant.objects.all()
        serializer = RestaurantSerializer(restaurants, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = RestaurantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RestaurantDetailV(APIView):
    def get_object(self, pk):
        try:
            return Restaurant.objects.get(pk=pk)
        except Restaurant.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        restaurant = self.get_object(pk)
        serializer = RestaurantSerializer(restaurant)
        return Response(serializer.data)

    def put(self, request, pk):
        restaurant = self.get_object(pk)
        serializer = RestaurantSerializer(restaurant, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        restaurant = self.get_object(pk)
        if restaurant.categories.exists() or restaurant.dishes.exists():
            return Response({"error": "Неможливо видалити, є залежні записи"}, status=status.HTTP_400_BAD_REQUEST)
        restaurant.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class CategoryV(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CategoryDetailV(APIView):
    def get_object(self, pk):
        try:
            return Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        category = self.get_object(pk)
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    def put(self, request, pk):
        category = self.get_object(pk)
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        category = self.get_object(pk)
        if category.dishes.exists():
            return Response({"error": "Неможливо видалити, є залежні записи"}, status=status.HTTP_400_BAD_REQUEST)
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class DishV(APIView):
    def get(self, request):
        dishes = Dish.objects.all()
        serializer = DishSerializer(dishes, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = DishSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class DishDetailV(APIView):
    def get_object(self, pk):
        try:
            return Dish.objects.get(pk=pk)
        except Dish.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        dish = self.get_object(pk)
        serializer = DishSerializer(dish)
        return Response(serializer.data)

    def put(self, request, pk):
        dish = self.get_object(pk)
        serializer = DishSerializer(dish, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        dish = self.get_object(pk)
        dish.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class FavoriteRestaurantV(APIView): #will be redone
    def get(self, request):
        favorites = FavoriteRestaurant.objects.all()
        serializer = FavoriteRestaurantSerializer(favorites, many=True)
        return Response(serializer.data)

    def post(self, request):
        user = request.data.get('user')
        restaurant = request.data.get('restaurant')
        if FavoriteRestaurant.objects.filter(user_id=user, restaurant_id=restaurant).exists():
            return Response({"error": "Вже в обраному"}, status=status.HTTP_400_BAD_REQUEST)
        serializer = FavoriteRestaurantSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FavoriteRestaurantDetailV(APIView): #will be redone
    def get_object(self, pk):
        try:
            return FavoriteRestaurant.objects.get(pk=pk)
        except FavoriteRestaurant.DoesNotExist:
            raise Http404

    def delete(self, request, pk):
        favorite = self.get_object(pk)
        favorite.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class FavoriteDishV(APIView):#will be redone
    def get(self, request):
        favorites = FavoriteDish.objects.all()
        serializer = FavoriteDishSerializer(favorites, many=True)
        return Response(serializer.data)

    def post(self, request):
        user = request.data.get('user')
        dish = request.data.get('dish')
        if FavoriteDish.objects.filter(user_id=user, dish_id=dish).exists():
            return Response({"error": "Вже в фаворитах"}, status=status.HTTP_400_BAD_REQUEST)
        serializer = FavoriteDishSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FavoriteDishDetailV(APIView): #will be redone
    def get_object(self, pk):
        try:
            return FavoriteDish.objects.get(pk=pk)
        except FavoriteDish.DoesNotExist:
            raise Http404

    def delete(self, request, pk):
        favorite = self.get_object(pk)
        favorite.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

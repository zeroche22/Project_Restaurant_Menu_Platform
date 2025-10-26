import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from api.models import Restaurant, Dish, Favorite

User = get_user_model()

@pytest.fixture(scope="function")
def api_client():
    return APIClient()

@pytest.fixture(scope="function")
def user(db):
    return User.objects.create_user(
        username='adminuser',
        password='1234',
        email='admin@example.com'
    )

@pytest.fixture(scope="function")
def test_restaurant(db):
    return Restaurant.objects.create(
        name='Test Cafe',
        cuisine='Ukrainian',
        contact='123-456'
    )

@pytest.fixture(scope="function")
def test_dish(test_restaurant, db):
    return Dish.objects.create(
        restaurant=test_restaurant,
        name='Borshch',
        price= 350
    )
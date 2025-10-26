import pytest
from django.urls import reverse
from api.models import Restaurant, Dish

RESTAURANT_LIST_URL = reverse('restaurant-list')

def restaurant_detail_url(pk):
    return reverse('restaurant-detail', kwargs={'pk': pk})


@pytest.mark.django_db
def test_get_restaurant_list(api_client, test_restaurant):
    response = api_client.get(RESTAURANT_LIST_URL, format="json")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]['name'] == test_restaurant.name


@pytest.mark.django_db
def test_create_restaurant_successfully(api_client):
    payload = {
        'name': 'Megaaa Cheburek',
        'cuisine': 'Crimean Tatar',
        'contact': 'Crimea - Ukraine',
    }
    response = api_client.post(RESTAURANT_LIST_URL, payload, format="json")

    assert response.status_code == 201
    assert Restaurant.objects.count() == 1
    assert response.data['name'] == 'Megaaa Cheburek'


@pytest.mark.django_db
def test_get_restaurant_detail(api_client, test_restaurant):
    url = restaurant_detail_url(test_restaurant.pk)
    response = api_client.get(url, format="json")

    assert response.status_code == 200
    assert response.data['name'] == test_restaurant.name


@pytest.mark.django_db
def test_delete_restaurant_successfully_without_dishes(api_client, test_restaurant):
    url = restaurant_detail_url(test_restaurant.pk)
    response = api_client.delete(url, format="json")

    assert response.status_code == 204
    assert Restaurant.objects.count() == 0


@pytest.mark.django_db
def test_delete_restaurant_with_dishes_returns(api_client, test_restaurant, test_dish):
    url = restaurant_detail_url(test_restaurant.pk)
    response = api_client.delete(url, format="json")

    assert response.status_code == 400
    assert Restaurant.objects.count() == 1

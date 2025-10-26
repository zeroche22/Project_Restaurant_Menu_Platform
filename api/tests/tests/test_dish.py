import pytest
from django.urls import reverse
from api.models import Dish


DISH_LIST_URL = reverse('dish-list')


def dish_detail_url(pk):
    return reverse('dish-detail', kwargs={'pk': pk})


@pytest.mark.django_db
def test_get_dish_list(api_client, test_dish):
    response = api_client.get(DISH_LIST_URL, format="json")

    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]['name'] == test_dish.name


@pytest.mark.django_db
def test_create_dish_successfully(api_client, test_restaurant):
    payload = {
        'name': 'Potato Varenyky from Poplavsky',
        'price': 22000,
        'restaurant': test_restaurant.pk
    }
    response = api_client.post(DISH_LIST_URL, payload, format="json")

    assert response.status_code == 201
    assert Dish.objects.count() == 1
    assert response.data['name'] == 'Potato Varenyky from Poplavsky'


@pytest.mark.django_db
def test_delete_dish_successfully(api_client, test_dish):
    url = dish_detail_url(test_dish.pk)
    response = api_client.delete(url, format="json")

    assert response.status_code == 204
    assert Dish.objects.count() == 0
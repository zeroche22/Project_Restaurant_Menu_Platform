import pytest
from django.urls import reverse
from api.models import Favorite


FAVORITE_LIST_URL = reverse('favorite-dish-list')


def favoritte_detail_url(pk):
    return reverse('favorite-dish-detail', kwargs={'pk': pk})


@pytest.mark.django_db
def test_create_favorite_no_auth(api_client, test_dish, test_restaurant):
    response = api_client.post(
        FAVORITE_LIST_URL,
        {
            'dish': test_dish.pk,
            'restaurant': test_restaurant.pk,
        },
        format="json"
    )
    assert response.status_code == 401


@pytest.mark.django_db
def test_get_favorite_empty_list(api_client, user):
    login_url = reverse('token_obtain_pair')
    tokens = api_client.post(
        login_url,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    ).data
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {tokens["access"]}')

    response = api_client.get(FAVORITE_LIST_URL, format="json")
    assert response.status_code == 200
    assert response.data == []


@pytest.mark.django_db
def test_get_favorite_list_with_item(api_client, user, test_dish, test_restaurant):
    Favorite.objects.create(user=user, dish=test_dish, restaurant=test_restaurant)
    login_url = reverse('token_obtain_pair')
    tokens = api_client.post(
        login_url,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    ).data
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {tokens["access"]}')

    response = api_client.get(FAVORITE_LIST_URL, format="json")
    assert response.status_code == 200
    assert len(response.data) == 1
    assert response.data[0]['dish']['id'] == test_dish.pk


@pytest.mark.django_db
def test_create_favorite_successfully(api_client, user, test_dish, test_restaurant):
    login_url = reverse('token_obtain_pair')
    tokens = api_client.post(
        login_url,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    ).data
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {tokens["access"]}')

    response = api_client.post(
        FAVORITE_LIST_URL,
        {
            'dish': test_dish.pk,
            'restaurant': test_restaurant.pk,
        },
        format="json"
    )
    assert response.status_code == 201
    assert response.data['dish']['id'] == test_dish.pk

    created_favorite = Favorite.objects.get(pk=response.data['id'])
    assert created_favorite.user == user


@pytest.mark.django_db
def test_delete_favorite_successfully(api_client, user, test_dish, test_restaurant):
    fav = Favorite.objects.create(user=user, dish=test_dish, restaurant=test_restaurant)
    login_url = reverse('token_obtain_pair')
    tokens = api_client.post(
        login_url,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    ).data
    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {tokens["access"]}')
    response = api_client.delete(favoritte_detail_url(fav.pk), format="json")
    assert response.status_code == 204
    assert Favorite.objects.count() == 0
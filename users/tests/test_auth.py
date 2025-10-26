import pytest
from django.urls import reverse

LOGIN_URL = reverse('token_obtain_pair')
LOGOUT_URL = reverse('logout')


@pytest.mark.django_db
def test_login_successfully(api_client, user):
    response = api_client.post(
        LOGIN_URL,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    )
    assert response.status_code == 200
    assert 'access' in response.data
    assert 'refresh' in response.data


@pytest.mark.django_db
def test_login_invalid_credentials(api_client, user):

    response = api_client.post(
        LOGIN_URL,
        {'username': 'adminuser', 'password': 'wrongpassworddd'},
        format="json"
    )
    assert response.status_code == 401


@pytest.mark.django_db
def test_logout_successfully(api_client, user):
    login_response = api_client.post(
        LOGIN_URL,
        {'username': 'adminuser', 'password': '1234'},
        format="json"
    )
    assert login_response.status_code == 200
    tokens = login_response.data

    api_client.credentials(HTTP_AUTHORIZATION=f'Bearer {tokens["access"]}')

    logout_response = api_client.post(LOGOUT_URL, {"refresh": tokens["refresh"]}, format="json")

    assert logout_response.status_code == 205
    assert logout_response.data['detail'] == "Logged out successfully"


@pytest.mark.django_db
def test_logout_without_auth(api_client):

    response = api_client.post(LOGOUT_URL, {"refresh": "some_token"}, format="json")
    assert response.status_code == 401
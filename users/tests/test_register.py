import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model

User = get_user_model()

REGISTER_URL = reverse('register')

@pytest.mark.django_db
def test_register_user_successfully(api_client):
    response = api_client.post(
        REGISTER_URL,
        {
            'username': 'newuser_1',
            'email': 'user1@example.com',
            'password': 'strong_password_123',
            'password2': 'strong_password_123',
        },
        format="json"
    )
    assert response.status_code == 201
    assert User.objects.count() == 1
    assert response.data['message'] == "User created successfully"

@pytest.mark.django_db
def test_register_user_with_unmatched_passwords_returns_400(api_client):
    response = api_client.post(
        REGISTER_URL,
        {
            'username': 'newuser_2',
            'email': 'user2@example.com',
            'password': 'aaaaaaaa',
            'password2': 'bbbbbbbb',
        },
        format="json"
    )
    assert response.status_code == 400

    assert "Passwords do not match" in response.data['non_field_errors']
    assert User.objects.count() == 0

@pytest.mark.django_db
def test_register_user_with_short_password_returns_400(api_client):
    response = api_client.post(
        REGISTER_URL,
        {
            'username': 'newuser_3',
            'email': 'user3@example.com',
            'password': 'short',
            'password2': 'short',
        },
        format="json"
    )
    assert response.status_code == 400
    assert "Password must be at least 8 characters" in response.data['non_field_errors']
    assert User.objects.count() == 0

@pytest.mark.django_db
def test_register_user_with_existing_username_returns_400(api_client, user):
    response = api_client.post(
        REGISTER_URL,
        {
            'username': 'adminuser',
            'email': 'user4@example.com',
            'password': 'password123',
            'password2': 'password123',
        },
        format="json"
    )
    assert response.status_code == 400
    assert "already exists" in response.data['username'][0]
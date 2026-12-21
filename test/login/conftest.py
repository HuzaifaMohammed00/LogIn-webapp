import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.core import mail
from signup.models import Profile

User = get_user_model()


# signup
@pytest.fixture()
def signin_data():
    return {
        "username": "Ahmed",
        "email": "ahmed@example.com",
        "password1": "strongpassword1",
        "password2": "strongpassword1",
    }


# login
@pytest.fixture
def active_user(db):
    user = User.objects.create_user(
        username="ali",
        email="ali@example.com",
        password="StrongPass123!",
        is_active=True,
    )
    Profile.objects.create(user=user, bio="Hello", country="SD")
    return user

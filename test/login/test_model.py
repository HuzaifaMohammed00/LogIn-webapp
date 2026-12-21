import pytest
from django.contrib.auth import get_user_model
from django.db import IntegrityError

User = get_user_model()


# the user and profile test
@pytest.mark.django_db
def test_user_and_profile_creation(active_user):
    assert active_user.username == "ali"
    assert active_user.check_password("StrongPass123!") is True
    assert str(active_user.profile) == "ali profile"


# the email not repeat
@pytest.mark.django_db
def test_email_dont_repeat(active_user):
    with pytest.raises(IntegrityError):
        User.objects.create_user(
            username="other_user", email="ALI@EXAMPLE.COM", password="StrongPass123X"
        )



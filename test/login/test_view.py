import pytest
from django.core import mail
from django.contrib.auth import get_user_model
from django.urls import reverse
import re

User = get_user_model()


# this for to now if the page signup is render it seccsfuly
def test_signup_page(client):
    url = reverse("signup:signup")
    response = client.get(url)
    assert response.status_code == 200


# this for to create a new account and to be sure evry prosse go correctly
@pytest.mark.django_db
def test_create_new_user(client, signin_data):
    url = reverse("signup:signup")
    response = client.post(url, data=signin_data)

    assert response.status_code == 302
    assert response.url == reverse("signup:verify_sent")

    user = User.objects.get(username=signin_data["username"])
    assert user.is_active is False

    assert len(mail.outbox) == 1
    assert mail.outbox[0].to == [signin_data["email"]]


# for to open the url that sent to you email and open it and activaite your account
@pytest.mark.django_db
def test_email_verification_activates_user(client, signin_data):
    client.post(reverse("signup:signup"), data=signin_data)
    user = User.objects.get(username=signin_data["username"])
    assert user.is_active is False

    email_body = str(mail.outbox[0].body)
    match = re.search(r"http://testserver(/verify/[^\s]+)", email_body)
    assert match is not None
    verify_url = match.group(1)

    respons = client.get(verify_url)
    assert respons.status_code == 200

    user.refresh_from_db()
    assert user.is_active is True


# this  for test a user is exist
def test_login_active_user(client, active_user):
    url = reverse("signup:login")
    response = client.post(
        url,
        data={"username": active_user.username, "password": "StrongPass123!"},
    )
    assert response.status_code == 302
    assert response.url == reverse("signup:profile")
    assert response.wsgi_request.user.is_authenticated


# test not allowe to any user enter the delet_ccount page
def test_delete_account_requires_login(client):
    url = reverse("signup:delete_account")
    response = client.get(url)

    assert response.status_code == 302  # to login page
    assert reverse("signup:login") in response.url


# test failed delete account
def test_delete_account_wrong_password(client, active_user):
    # login user
    client.force_login(active_user)

    url = reverse("signup:delete_account")
    response = client.post(url, data={"password": "WrongPassword999"})

    # the user will be in the same page and the account not deleted
    assert response.status_code == 200
    assert User.objects.filter(username=active_user.username).exists()


# test the account deleted seccesfuly
def test_delete_account_success(client, active_user):

    client.force_login(active_user)

    url = reverse("signup:delete_account")
    response = client.post(url, data={"password": "StrongPass123!"})

    # be sure that the message and account deleted
    assert response.status_code == 200
    assert response.context.get("deleted") is True
    assert not response.wsgi_request.user.is_authenticated
    assert not User.objects.filter(username=active_user.username).exists()

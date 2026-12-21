from django.shortcuts import render, redirect
from .forms import signupform, loginform
from django.http import HttpResponse
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import profileform
from django.db import transaction
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from .token import email_verification_token
from django.contrib import messages

# Create your views here.


## signup
def signup(request):
    if request.user.is_authenticated:
        return redirect("signup:profile")
    if request.method == "POST":
        form = signupform(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save(commit=False)
                user.is_active = False
                user.save()
                Profile.objects.create(user=user)
            send_verification_email(request, user)
            return redirect("signup:verify_sent")
    else:
        form = signupform()
    return render(request, "signup.html", {"form": form})


## verification email
def send_verification_email(request, user):
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = email_verification_token.make_token(user)
    link = request.build_absolute_uri(reverse("signup:verify_email", args=[uid, token]))
    send_mail(
        "Verify your email",
        f"Open this link to activate your account:\n{link}\n\n"
        "If you did not sign up, ignore this email.",
        None,
        [user.email],
    )


def verify_email(request, uidb64, token):
    User = get_user_model()
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user and email_verification_token.check_token(user, token):
        user.is_active = True
        user.save()
        return render(request, "verify_success.html")

    return render(request, "verify_failed.html")


def verify_sent(request):
    return render(request, "verify_sent.html")


## login
def loginuser(request):
    if request.user.is_authenticated:
        return redirect("signup:profile")
    if request.method == "POST":
        data = request.POST
        form = loginform(request, data)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("signup:profile")
    else:
        form = loginform()
    return render(request, "login.html", {"form": form})


## profile
@login_required(login_url="signup:login")
def profile(request):
    user_profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, "profile.html", {"profile": user_profile})


@login_required(login_url="signup:login")
def edit_profile(request):
    user_profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = profileform(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            return redirect("signup:profile")
    else:
        form = profileform(instance=user_profile)
    return render(request, "edit_profile.html", {"form": form})


def logoutuser(request):
    if request.method == "POST":
        logout(request)
        return redirect("signup:login")
    return redirect("signup:profile")


@login_required(login_url="signup:login")
def delete_account(request):
    if request.method == "POST":
        password = request.POST.get("password")
        user = request.user
        if user.check_password(password):
            logout(request)
            user.delete()
            messages.success(request, "The account deleted successfuly")
            return render(request, "delete_account.html", {"deleted": True})
        else:
            messages.error(request, "The password is wrong,The account is not deleted")
    return render(request, "delete_account.html")

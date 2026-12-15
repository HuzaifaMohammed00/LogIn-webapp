from django.shortcuts import render, redirect
from .forms import signupform, loginform
from django.http import HttpResponse
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import profileform
from django.db import transaction

# Create your views here.


## signup
def signup(request):
    if request.user.is_authenticated:
        return redirect("signup:profile")
    if request.method == "POST":
        form = signupform(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()
                Profile.objects.create(user=user)
            login(request, user, backend="django.contrib.auth.backends.ModelBackend")
            return redirect("signup:profile")
    else:
        form = signupform()
    return render(request, "signup.html", {"form": form})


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

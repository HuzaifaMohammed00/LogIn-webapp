from django.urls import path
from signup import views

app_name = "signup"
urlpatterns = [
    path("", views.loginuser, name="login"),
    path("signup/", views.signup, name="signup"),
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("logout/", views.logoutuser, name="logout"),
]

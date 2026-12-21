from django.urls import path, reverse_lazy
from signup import views
from django.contrib.auth import views as auth_views

app_name = "signup"
urlpatterns = [
    ## form to enter email address
    path(
        "password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="passwordreset/password_reset.html",
            email_template_name="passwordreset/password_reset_email.txt",
            subject_template_name="passwordreset/password_reset_subject.txt",
            success_url=reverse_lazy("signup:password_reset_done"),
        ),
        name="password_reset",
    ),
    ## Message saying the email has been sent
    path(
        "password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="passwordreset/password_reset_done.html"
        ),
        name="password_reset_done",
    ),
    # Form to enter the new password
    path(
        "password-reset-confirm/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="passwordreset/password_reset_confirm.html",
            success_url=reverse_lazy("signup:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    ##complete
    path(
        "password_reset_complete/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="passwordreset/password_reset_complete.html"
        ),
        name="password_reset_complete",
    ),
    path("verify/sent/", views.verify_sent, name="verify_sent"),
    path("verify/<uidb64>/<token>/", views.verify_email, name="verify_email"),
    path("", views.loginuser, name="login"),
    path("signup/", views.signup, name="signup"),
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("logout/", views.logoutuser, name="logout"),
    path("profile/delete/", views.delete_account, name="delete_account"),
]

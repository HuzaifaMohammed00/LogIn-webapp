from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from .models import Profile
from django.contrib.auth import get_user_model

CustomUser = get_user_model()


class signupform(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email", "username")
      
    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if CustomUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email cannot be used.")
        return email


class loginform(AuthenticationForm):
    pass


class profileform(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ("bio", "country")

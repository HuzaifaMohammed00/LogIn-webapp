from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django_countries.fields import CountryField

# Create your models here.


from django.db.models.functions import Lower
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(Lower("email"), name="unique_email_ci")
        ]


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    bio = models.TextField(max_length=300, blank=True)
    country = CountryField(blank=True)

    def __str__(self):
        return f"{self.user.username} profile"


from django.db import models
from django.contrib.auth.models import User


class AdminRecoveryProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="recovery_profile"
    )

    phone_number = models.CharField(
        max_length=15,
        unique=True
    )

    is_phone_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Recovery Profile - {self.user.username}"

from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    id = models.BigAutoField(primary_key=True)  # Ensures ID starts from 1001+
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        if not self.id:  # Ensure user IDs start at 1001+
            last_user = CustomUser.objects.order_by('-id').first()
            self.id = 1001 if not last_user else last_user.id + 1
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"



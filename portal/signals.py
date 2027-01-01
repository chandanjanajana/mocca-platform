from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.db import IntegrityError

User = get_user_model()

@receiver(post_save, sender=User)
def create_basic_profile(sender, instance, created, **kwargs):
    # Vendor profiles are created only after a seller application.
    pass

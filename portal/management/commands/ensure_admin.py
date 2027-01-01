import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Create the initial MOCCA administrator from Render environment variables."

    def handle(self, *args, **options):
        username = os.getenv("MOCCA_ADMIN_USERNAME", "").strip()
        password = os.getenv("MOCCA_ADMIN_PASSWORD", "")
        email = os.getenv("MOCCA_ADMIN_EMAIL", "").strip()

        if not username or not password:
            self.stdout.write(
                self.style.WARNING(
                    "MOCCA_ADMIN_USERNAME or MOCCA_ADMIN_PASSWORD is not configured; "
                    "skipping initial administrator setup."
                )
            )
            return

        User = get_user_model()
        user = User.objects.filter(**{User.USERNAME_FIELD: username}).first()

        if user:
            if not user.is_staff or not user.is_superuser:
                user.is_staff = True
                user.is_superuser = True
                if email and hasattr(user, "email"):
                    user.email = email
                user.set_password(password)
                user.save()
                self.stdout.write(self.style.SUCCESS("Existing account granted administrator access and its password was reset from the configured secret."))
            else:
                self.stdout.write("Initial administrator already exists; no changes made.")
            return

        fields = {User.USERNAME_FIELD: username}
        if email and any(field.name == "email" for field in User._meta.fields):
            fields["email"] = email
        user = User(**fields)
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()
        self.stdout.write(self.style.SUCCESS("Initial MOCCA administrator created."))

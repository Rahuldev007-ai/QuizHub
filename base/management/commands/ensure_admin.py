import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from account.models import Profile


class Command(BaseCommand):
    help = "Ensure the default superuser admin account and profile exist."

    def handle(self, *args, **options):
        username = os.environ.get("ADMIN_USERNAME", "root")
        password = os.environ.get("ADMIN_PASSWORD", "Admin@123")
        email = os.environ.get("ADMIN_EMAIL", "rahul@gmail.com")

        user, created = User.objects.get_or_create(
            username=username,
            defaults={"email": email},
        )
        user.email = user.email or email
        user.is_superuser = True
        user.is_staff = True
        user.is_active = True
        user.set_password(password)
        user.save()

        Profile.objects.get_or_create(user=user)

        action = "Created" if created else "Verified/Updated"
        self.stdout.write(self.style.SUCCESS(f"{action} admin user '{username}' successfully."))

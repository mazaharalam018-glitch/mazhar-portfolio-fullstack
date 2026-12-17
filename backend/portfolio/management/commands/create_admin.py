
import os

from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model


class Command(BaseCommand):
    help = "Create production admin account securely."

    def handle(self, *args, **options):
        username = os.environ.get("ADMIN_BOOTSTRAP_USERNAME")
        email = os.environ.get("ADMIN_BOOTSTRAP_EMAIL")
        password = os.environ.get("ADMIN_BOOTSTRAP_PASSWORD")
        token = os.environ.get("ADMIN_BOOTSTRAP_TOKEN")
        expected_token = os.environ.get("ADMIN_BOOTSTRAP_EXPECTED_TOKEN")

        if not all([username, email, password, token, expected_token]):
            raise CommandError("Required admin bootstrap environment variables are missing.")

        if token != expected_token:
            raise CommandError("Admin bootstrap token verification failed.")

        User = get_user_model()

        if User.objects.filter(username=username).exists():
            self.stdout.write("Admin user already exists. No changes made.")
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )

        self.stdout.write(self.style.SUCCESS("Production admin created successfully."))

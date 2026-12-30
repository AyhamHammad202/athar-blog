import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create the 'admin' superuser from DJANGO_SUPERUSER_PASSWORD if none exists."

    def handle(self, **options):
        users = get_user_model().objects
        password = os.getenv("DJANGO_SUPERUSER_PASSWORD")
        if password and not users.filter(is_superuser=True).exists():
            users.create_superuser("admin", password=password)
            self.stdout.write("Created superuser 'admin'.")

import os

os.environ.setdefault("DJANGO_SECRET_KEY", "testing-only-not-a-secret")

from .base import *  # noqa: E402,F403

DEBUG = False
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

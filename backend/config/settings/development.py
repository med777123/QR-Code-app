import os

os.environ.setdefault("DJANGO_SECRET_KEY", "development-only-not-a-secret")

from .base import *  # noqa: E402,F403

DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "backend", "proxy"]

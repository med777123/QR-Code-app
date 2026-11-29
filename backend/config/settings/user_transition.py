"""One-time settings for Phase 01 databases before enabling CustomUser."""

from .base import *  # noqa: F403

AUTH_USER_MODEL = "auth.User"
SILENCED_SYSTEM_CHECKS = ["fields.E304", "fields.E305"]

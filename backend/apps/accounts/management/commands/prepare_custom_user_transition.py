from django.conf import settings
from django.core.management import BaseCommand, CommandError, call_command
from django.db import connection


class Command(BaseCommand):
    help = "Safely create accounts.CustomUser before switching an existing Phase 01 database."
    requires_system_checks: list[str] = []

    def handle(self, *args, **options):
        if settings.AUTH_USER_MODEL != "auth.User":
            raise CommandError("Run this command with config.settings.user_transition.")

        tables = set(connection.introspection.table_names())
        if "accounts_customuser" in tables:
            self.stdout.write(self.style.SUCCESS("accounts.CustomUser is already prepared."))
            return

        legacy_users = self._count("auth_user", tables)
        admin_logs = self._count("django_admin_log", tables)
        if legacy_users or admin_logs:
            raise CommandError(
                "Transition refused: legacy identity data exists "
                f"(auth_user={legacy_users}, django_admin_log={admin_logs})."
            )

        call_command("migrate", "accounts", "0001", interactive=False, skip_checks=True)
        self.stdout.write(self.style.SUCCESS("accounts.CustomUser transition prepared."))

    @staticmethod
    def _count(table: str, tables: set[str]) -> int:
        if table not in tables:
            return 0
        with connection.cursor() as cursor:
            cursor.execute(f'SELECT COUNT(*) FROM "{table}"')
            return cursor.fetchone()[0]

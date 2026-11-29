from django.core.management import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = "Report whether the current PostgreSQL runtime role can enforce tenant RLS."
    tenant_tables = (
        "tenancy_business",
        "tenancy_businessprofile",
        "tenancy_businesslocation",
        "tenancy_businessmembership",
        "tenancy_invitation",
        "tenancy_role",
        "subscriptions_subscription",
        "subscriptions_subscriptionhistory",
        "audit_auditlog",
    )

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT current_user, rolsuper, rolbypassrls
                FROM pg_roles
                WHERE rolname = current_user
                """
            )
            role, is_superuser, bypass_rls = cursor.fetchone()
            cursor.execute(
                """
                SELECT c.relname,
                       c.relowner = (SELECT oid FROM pg_roles WHERE rolname = current_user),
                       c.relrowsecurity,
                       c.relforcerowsecurity,
                       EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = c.oid)
                FROM pg_class c
                WHERE c.relkind = 'r' AND c.relname = ANY(%s)
                """,
                [list(self.tenant_tables)],
            )
            table_state = {row[0]: row[1:] for row in cursor.fetchall()}

        all_tables_present = set(table_state) == set(self.tenant_tables)
        owns_tenant_table = any(state[0] for state in table_state.values())
        role_split_ready = not (is_superuser or bypass_rls or owns_tenant_table)
        policies_ready = all_tables_present and all(
            rls_enabled and rls_forced and has_policy
            for _, rls_enabled, rls_forced, has_policy in table_state.values()
        )
        ready = role_split_ready and policies_ready
        self.stdout.write(f"role={role}")
        self.stdout.write(f"superuser={str(is_superuser).lower()}")
        self.stdout.write(f"bypass_rls={str(bypass_rls).lower()}")
        self.stdout.write(f"owns_tenant_tables={str(owns_tenant_table).lower()}")
        self.stdout.write(f"all_tenant_tables_present={str(all_tables_present).lower()}")
        self.stdout.write(f"role_split_ready={str(role_split_ready).lower()}")
        self.stdout.write(f"rls_policies_ready={str(policies_ready).lower()}")
        self.stdout.write(f"rls_runtime_ready={str(ready).lower()}")

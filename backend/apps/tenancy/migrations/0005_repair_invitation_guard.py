from importlib import import_module

from django.db import migrations

role_guard = import_module("apps.tenancy.migrations.0002_cross_tenant_role_guards")
inviter_guard = import_module("apps.tenancy.migrations.0003_invitation_inviter_guard")
RESTORE_ROLE_FUNCTION = role_guard.CREATE_FUNCTION
CREATE_INVITER_FUNCTION = inviter_guard.CREATE_FUNCTION
CREATE_INVITER_TRIGGER = inviter_guard.CREATE_TRIGGER


DROP_INVITER_TRIGGER = "DROP TRIGGER IF EXISTS invitation_inviter_guard ON tenancy_invitation;"
FORWARD_SQL = "\n".join(
    [RESTORE_ROLE_FUNCTION, CREATE_INVITER_FUNCTION, DROP_INVITER_TRIGGER, CREATE_INVITER_TRIGGER]
)


class Migration(migrations.Migration):
    dependencies = [("tenancy", "0004_alter_businesslocation_options_and_more")]

    operations = [migrations.RunSQL(FORWARD_SQL)]

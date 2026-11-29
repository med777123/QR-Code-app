from django.db import migrations


CREATE_FUNCTION = """
CREATE OR REPLACE FUNCTION esix_validate_invitation_inviter()
RETURNS trigger AS $$
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM tenancy_businessmembership
        WHERE business_id = NEW.business_id
          AND user_id = NEW.invited_by_id
          AND status = 'active'
    ) THEN
        RAISE EXCEPTION 'inviter is not an active business member' USING ERRCODE = '23514';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
"""

CREATE_TRIGGER = """
CREATE TRIGGER invitation_inviter_guard
BEFORE INSERT OR UPDATE OF business_id, invited_by_id ON tenancy_invitation
FOR EACH ROW EXECUTE FUNCTION esix_validate_invitation_inviter();
"""


class Migration(migrations.Migration):
    dependencies = [("tenancy", "0002_cross_tenant_role_guards")]

    operations = [
        migrations.RunSQL(
            CREATE_FUNCTION,
            reverse_sql="DROP FUNCTION IF EXISTS esix_validate_invitation_inviter() CASCADE;",
        ),
        migrations.RunSQL(
            CREATE_TRIGGER,
            reverse_sql="DROP TRIGGER IF EXISTS invitation_inviter_guard ON tenancy_invitation;",
        ),
    ]

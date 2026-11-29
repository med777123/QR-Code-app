from django.db import migrations


CREATE_FUNCTION = """
CREATE OR REPLACE FUNCTION esix_validate_tenant_role()
RETURNS trigger AS $$
DECLARE
    role_business uuid;
BEGIN
    SELECT business_id INTO role_business FROM tenancy_role WHERE id = NEW.role_id;
    IF role_business IS NOT NULL AND role_business <> NEW.business_id THEN
        RAISE EXCEPTION 'role belongs to another business' USING ERRCODE = '23514';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;
"""

CREATE_MEMBERSHIP_TRIGGER = """
CREATE TRIGGER membership_tenant_role_guard
BEFORE INSERT OR UPDATE OF business_id, role_id ON tenancy_businessmembership
FOR EACH ROW EXECUTE FUNCTION esix_validate_tenant_role();
"""

CREATE_INVITATION_TRIGGER = """
CREATE TRIGGER invitation_tenant_role_guard
BEFORE INSERT OR UPDATE OF business_id, role_id ON tenancy_invitation
FOR EACH ROW EXECUTE FUNCTION esix_validate_tenant_role();
"""


class Migration(migrations.Migration):
    dependencies = [("tenancy", "0001_initial")]

    operations = [
        migrations.RunSQL(
            CREATE_FUNCTION,
            reverse_sql="DROP FUNCTION IF EXISTS esix_validate_tenant_role() CASCADE;",
        ),
        migrations.RunSQL(
            CREATE_MEMBERSHIP_TRIGGER,
            reverse_sql=(
                "DROP TRIGGER IF EXISTS membership_tenant_role_guard "
                "ON tenancy_businessmembership;"
            ),
        ),
        migrations.RunSQL(
            CREATE_INVITATION_TRIGGER,
            reverse_sql=(
                "DROP TRIGGER IF EXISTS invitation_tenant_role_guard ON tenancy_invitation;"
            ),
        ),
    ]

from django.db import migrations


CREATE_FUNCTION = """
CREATE OR REPLACE FUNCTION esix_reject_audit_mutation()
RETURNS trigger AS $$
BEGIN
    RAISE EXCEPTION 'audit logs are append-only';
END;
$$ LANGUAGE plpgsql;
"""

CREATE_TRIGGER = """
CREATE TRIGGER audit_log_append_only
BEFORE UPDATE OR DELETE ON audit_auditlog
FOR EACH ROW EXECUTE FUNCTION esix_reject_audit_mutation();
"""

DROP_TRIGGER = "DROP TRIGGER IF EXISTS audit_log_append_only ON audit_auditlog;"
DROP_FUNCTION = "DROP FUNCTION IF EXISTS esix_reject_audit_mutation();"


class Migration(migrations.Migration):
    dependencies = [("audit", "0001_initial")]

    operations = [
        migrations.RunSQL(CREATE_FUNCTION, reverse_sql=DROP_FUNCTION),
        migrations.RunSQL(CREATE_TRIGGER, reverse_sql=DROP_TRIGGER),
    ]

from django.db import migrations


def retarget_admin_log_user(apps, schema_editor):
    connection = schema_editor.connection
    if "django_admin_log" not in connection.introspection.table_names():
        return

    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT format_type(a.atttypid, a.atttypmod)
            FROM pg_attribute a
            WHERE a.attrelid = 'django_admin_log'::regclass
              AND a.attname = 'user_id'
              AND NOT a.attisdropped
            """
        )
        column_type = cursor.fetchone()[0]
        if column_type == "uuid":
            return

        cursor.execute("SELECT COUNT(*) FROM django_admin_log")
        if cursor.fetchone()[0]:
            raise RuntimeError("Cannot retarget a non-empty django_admin_log automatically.")

        cursor.execute(
            """
            SELECT conname
            FROM pg_constraint
            WHERE conrelid = 'django_admin_log'::regclass
              AND contype = 'f'
              AND (
                  SELECT attnum FROM pg_attribute
                  WHERE attrelid = 'django_admin_log'::regclass AND attname = 'user_id'
              ) = ANY(conkey)
            """
        )
        for (constraint_name,) in cursor.fetchall():
            quoted_name = connection.ops.quote_name(constraint_name)
            cursor.execute(f"ALTER TABLE django_admin_log DROP CONSTRAINT {quoted_name}")

        cursor.execute(
            "ALTER TABLE django_admin_log ALTER COLUMN user_id TYPE uuid USING NULL::uuid"
        )
        cursor.execute(
            """
            ALTER TABLE django_admin_log
            ADD CONSTRAINT django_admin_log_user_id_accounts_fk
            FOREIGN KEY (user_id) REFERENCES accounts_customuser(id)
            DEFERRABLE INITIALLY DEFERRED
            """
        )


class Migration(migrations.Migration):
    dependencies = [("accounts", "0001_initial")]

    operations = [migrations.RunPython(retarget_admin_log_user)]

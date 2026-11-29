from django.db import migrations


def restore_admin_content_type_fk(apps, schema_editor):
    connection = schema_editor.connection
    tables = set(connection.introspection.table_names())
    if not {"django_admin_log", "django_content_type"}.issubset(tables):
        return

    with connection.cursor() as cursor:
        cursor.execute(
            """
            SELECT EXISTS (
                SELECT 1 FROM pg_constraint
                WHERE conrelid = 'django_admin_log'::regclass
                  AND confrelid = 'django_content_type'::regclass
                  AND contype = 'f'
            )
            """
        )
        if cursor.fetchone()[0]:
            return
        cursor.execute(
            """
            ALTER TABLE django_admin_log
            ADD CONSTRAINT django_admin_log_content_type_id_restored_fk
            FOREIGN KEY (content_type_id) REFERENCES django_content_type(id)
            DEFERRABLE INITIALLY DEFERRED
            """
        )


class Migration(migrations.Migration):
    dependencies = [("accounts", "0003_alter_customuser_options_and_more")]

    operations = [migrations.RunPython(restore_admin_content_type_fk, migrations.RunPython.noop)]

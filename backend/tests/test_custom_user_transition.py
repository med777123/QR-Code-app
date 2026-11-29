import os
import subprocess
import uuid
from pathlib import Path

import psycopg
from psycopg import sql

BACKEND_ROOT = Path(__file__).parents[1]


def _maintenance_connection():
    return psycopg.connect(
        dbname="postgres",
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.environ["POSTGRES_HOST"],
        port=os.environ.get("POSTGRES_PORT", "5432"),
        autocommit=True,
    )


def _manage(database: str, *arguments: str, settings: str, check: bool = True):
    environment = os.environ.copy()
    environment["POSTGRES_DB"] = database
    environment["DJANGO_SETTINGS_MODULE"] = settings
    return subprocess.run(
        ["python", "manage.py", *arguments],
        cwd=BACKEND_ROOT,
        env=environment,
        check=check,
        capture_output=True,
        text=True,
    )


def _create_database(connection, name: str) -> None:
    connection.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(name)))


def _drop_database(connection, name: str) -> None:
    connection.execute(sql.SQL("DROP DATABASE {} WITH (FORCE)").format(sql.Identifier(name)))


def test_phase_one_admin_foreign_key_is_retargeted_to_uuid_custom_user():
    database = f"transition_{uuid.uuid4().hex}"
    with _maintenance_connection() as maintenance:
        _create_database(maintenance, database)
        try:
            _manage(
                database,
                "migrate",
                "admin",
                "--noinput",
                settings="config.settings.user_transition",
            )
            with psycopg.connect(
                dbname=database,
                user=os.environ["POSTGRES_USER"],
                password=os.environ["POSTGRES_PASSWORD"],
                host=os.environ["POSTGRES_HOST"],
            ) as probe:
                before = probe.execute(
                    """
                    SELECT data_type FROM information_schema.columns
                    WHERE table_name = 'django_admin_log' AND column_name = 'user_id'
                    """
                ).fetchone()[0]
            assert before in {"integer", "bigint"}

            _manage(
                database,
                "prepare_custom_user_transition",
                settings="config.settings.user_transition",
            )
            _manage(database, "migrate", "--noinput", settings="config.settings.testing")

            with psycopg.connect(
                dbname=database,
                user=os.environ["POSTGRES_USER"],
                password=os.environ["POSTGRES_PASSWORD"],
                host=os.environ["POSTGRES_HOST"],
            ) as probe:
                after = probe.execute(
                    """
                    SELECT data_type FROM information_schema.columns
                    WHERE table_name = 'django_admin_log' AND column_name = 'user_id'
                    """
                ).fetchone()[0]
                targets = {
                    row[0]
                    for row in probe.execute(
                        """
                    SELECT confrelid::regclass::text
                    FROM pg_constraint
                    WHERE conrelid = 'django_admin_log'::regclass
                      AND contype = 'f'
                    """
                    ).fetchall()
                }
            assert after == "uuid"
            assert targets == {"accounts_customuser", "django_content_type"}
        finally:
            _drop_database(maintenance, database)


def test_transition_refuses_legacy_identity_rows():
    database = f"transition_guard_{uuid.uuid4().hex}"
    with _maintenance_connection() as maintenance:
        _create_database(maintenance, database)
        try:
            _manage(
                database,
                "migrate",
                "auth",
                "--noinput",
                settings="config.settings.user_transition",
            )
            _manage(
                database,
                "shell",
                "-c",
                "from django.contrib.auth.models import User; User.objects.create_user('legacy')",
                settings="config.settings.user_transition",
            )
            result = _manage(
                database,
                "prepare_custom_user_transition",
                settings="config.settings.user_transition",
                check=False,
            )
            assert result.returncode != 0
            assert "Transition refused: legacy identity data exists" in result.stderr
        finally:
            _drop_database(maintenance, database)

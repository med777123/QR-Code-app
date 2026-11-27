from unittest.mock import patch

from django.test import SimpleTestCase


class HealthApiTests(SimpleTestCase):
    def test_health_returns_service_identity(self) -> None:
        response = self.client.get("/api/v1/health/")

        assert response.status_code == 200
        assert response.headers["Content-Type"] == "application/json"
        assert response.json() == {
            "service": "esix-smart-business-api",
            "status": "ok",
            "version": "1.0.0",
        }

    @patch("apps.core.views.migrations_are_ready", return_value=True)
    @patch("apps.core.views.database_is_ready", return_value=True)
    def test_ready_returns_each_dependency_check(
        self, database_check: object, migration_check: object
    ) -> None:
        response = self.client.get("/api/v1/ready/")

        assert response.status_code == 200
        assert response.json() == {
            "checks": {"database": "ok", "migrations": "ok"},
            "status": "ready",
        }

    @patch("apps.core.views.migrations_are_ready", return_value=True)
    @patch("apps.core.views.database_is_ready", return_value=False)
    def test_ready_rejects_an_unavailable_database(
        self, database_check: object, migration_check: object
    ) -> None:
        response = self.client.get("/api/v1/ready/")

        assert response.status_code == 503
        assert response.json() == {
            "checks": {"database": "failed", "migrations": "ok"},
            "status": "not_ready",
        }

    @patch("apps.core.views.migrations_are_ready", return_value=False)
    @patch("apps.core.views.database_is_ready", return_value=True)
    def test_ready_rejects_pending_migrations(
        self, database_check: object, migration_check: object
    ) -> None:
        response = self.client.get("/api/v1/ready/")

        assert response.status_code == 503
        assert response.json() == {
            "checks": {"database": "ok", "migrations": "pending"},
            "status": "not_ready",
        }

from django.test import SimpleTestCase


class ApiDocumentationTests(SimpleTestCase):
    def test_openapi_schema_is_available(self) -> None:
        response = self.client.get("/api/v1/schema/")

        assert response.status_code == 200
        assert response.headers["Content-Type"].startswith("application/vnd.oai.openapi")

    def test_swagger_ui_is_available(self) -> None:
        response = self.client.get("/api/v1/docs/")

        assert response.status_code == 200
        assert b"ESIX Smart Business API" in response.content

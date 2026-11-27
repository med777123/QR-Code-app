from django.db import DatabaseError, connection
from django.db.migrations.executor import MigrationExecutor
from drf_spectacular.utils import OpenApiTypes, extend_schema
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.status import HTTP_503_SERVICE_UNAVAILABLE
from rest_framework.views import APIView


def database_is_ready() -> bool:
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            return cursor.fetchone() == (1,)
    except DatabaseError:
        return False


def migrations_are_ready() -> bool:
    try:
        executor = MigrationExecutor(connection)
        return executor.migration_plan(executor.loader.graph.leaf_nodes()) == []
    except DatabaseError:
        return False


class HealthView(APIView):
    authentication_classes: list[type] = []
    permission_classes: list[type] = []

    @extend_schema(responses=OpenApiTypes.OBJECT)
    def get(self, request: Request) -> Response:
        return Response(
            {
                "service": "esix-smart-business-api",
                "status": "ok",
                "version": "1.0.0",
            }
        )


class ReadinessView(APIView):
    authentication_classes: list[type] = []
    permission_classes: list[type] = []

    @extend_schema(responses=OpenApiTypes.OBJECT)
    def get(self, request: Request) -> Response:
        database_ready = database_is_ready()
        migrations_ready = migrations_are_ready()
        ready = database_ready and migrations_ready

        return Response(
            {
                "checks": {
                    "database": "ok" if database_ready else "failed",
                    "migrations": "ok" if migrations_ready else "pending",
                },
                "status": "ready" if ready else "not_ready",
            },
            status=None if ready else HTTP_503_SERVICE_UNAVAILABLE,
        )

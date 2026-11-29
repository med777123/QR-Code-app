from rest_framework.permissions import BasePermission

from .permission_service import has_permission


class HasTenantPermission(BasePermission):
    message = "An active business and permission are required."

    def has_permission(self, request, view) -> bool:
        context = getattr(request, "tenant", None)
        permission_code = getattr(view, "permission_code", None)
        return bool(context and permission_code and has_permission(context, permission_code))

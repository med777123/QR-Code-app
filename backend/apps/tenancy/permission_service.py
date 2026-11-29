from django.core.exceptions import PermissionDenied

from .services import TenantContext


def has_permission(context: TenantContext, permission_code: str) -> bool:
    if context.membership.user.is_superuser:
        return True
    return context.membership.role.permissions.filter(code=permission_code).exists()


def require_permission(context: TenantContext, permission_code: str) -> None:
    if not has_permission(context, permission_code):
        raise PermissionDenied("This action is not permitted.")

from django.core.exceptions import PermissionDenied

from .services import resolve_tenant


class TenantContextMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = None
        business_id = request.session.get("active_business_id")
        if business_id and getattr(request.user, "is_authenticated", False):
            try:
                request.tenant = resolve_tenant(request.user, business_id)
            except PermissionDenied:
                request.session.pop("active_business_id", None)
        return self.get_response(request)

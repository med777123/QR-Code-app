import re
import uuid
from dataclasses import dataclass
from pathlib import PurePosixPath

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import models

from .models import Business, BusinessMembership


@dataclass(frozen=True)
class TenantContext:
    business: Business
    membership: BusinessMembership


@dataclass(frozen=True)
class TenantJobEnvelope:
    business_id: uuid.UUID

    def __post_init__(self):
        try:
            normalized = uuid.UUID(str(self.business_id))
        except (ValueError, TypeError, AttributeError) as exc:
            raise ValueError("A valid business UUID is required.") from exc
        object.__setattr__(self, "business_id", normalized)


def resolve_tenant(user, business_id: uuid.UUID | str) -> TenantContext:
    if not getattr(user, "is_authenticated", False):
        raise PermissionDenied("Authentication is required.")
    try:
        membership = BusinessMembership.all_objects.select_related("business", "role").get(
            user=user,
            business_id=business_id,
            status=BusinessMembership.Status.ACTIVE,
            business__status=Business.Status.ACTIVE,
        )
    except (BusinessMembership.DoesNotExist, ValidationError, ValueError, TypeError) as exc:
        raise PermissionDenied("The selected business is unavailable.") from exc
    return TenantContext(business=membership.business, membership=membership)


def select_tenant_by_slug(user, slug: str) -> TenantContext:
    try:
        membership = BusinessMembership.all_objects.select_related("business", "role").get(
            user=user,
            business__slug=slug,
            status=BusinessMembership.Status.ACTIVE,
            business__status=Business.Status.ACTIVE,
        )
    except BusinessMembership.DoesNotExist as exc:
        raise PermissionDenied("The selected business is unavailable.") from exc
    return TenantContext(business=membership.business, membership=membership)


def build_tenant_export_queryset(model: type[models.Model], business: Business):
    manager = model.objects
    if not hasattr(manager, "for_business"):
        raise TypeError("Exported models must expose a tenant-scoped manager.")
    return manager.for_business(business)


def tenant_media_path(business_id: uuid.UUID, category: str, filename: str) -> str:
    try:
        business_id = uuid.UUID(str(business_id))
    except (ValueError, TypeError, AttributeError) as exc:
        raise ValueError("A valid business UUID is required.") from exc
    if not re.fullmatch(r"[a-z0-9_-]+", category):
        raise ValueError("A safe media category is required.")
    safe_filename = PurePosixPath(filename.replace("\\", "/")).name
    if safe_filename in {"", ".", ".."}:
        raise ValueError("A safe media category and filename are required.")
    return f"tenants/{business_id}/{category}/{safe_filename}"


def validate_job_object(
    model: type[models.Model], envelope: TenantJobEnvelope, object_id: uuid.UUID
):
    manager = model.objects
    if not hasattr(manager, "for_business"):
        raise TypeError("Job models must expose a tenant-scoped manager.")
    try:
        object_id = uuid.UUID(str(object_id))
        business = Business.objects.get(pk=envelope.business_id, status=Business.Status.ACTIVE)
        return manager.for_business(business).get(pk=object_id)
    except (Business.DoesNotExist, model.DoesNotExist, ValueError, TypeError) as exc:
        raise PermissionDenied("The job object is unavailable.") from exc

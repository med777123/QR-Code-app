import uuid

from django.conf import settings
from django.db import models

from apps.tenancy.models import Business, TenantScopeRequired


class ImmutableAuditQuerySet(models.QuerySet):
    def for_business(self, business: Business):
        if business is None:
            raise ValueError("A validated business is required")
        return self.filter(business=business)

    def update(self, **kwargs):
        raise TypeError("Audit logs are append-only.")

    def delete(self):
        raise TypeError("Audit logs are append-only.")


class AuditManager(models.Manager):
    use_in_migrations = True

    def get_queryset(self):
        raise TenantScopeRequired("Use for_business() or the explicit all_objects manager.")

    def for_business(self, business: Business):
        if business is None:
            raise ValueError("A validated business is required")
        return ImmutableAuditQuerySet(self.model, using=self._db).filter(business=business)


class AuditLog(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(
        Business, on_delete=models.PROTECT, related_name="audit_logs", null=True, blank=True
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="audit_logs",
        null=True,
        blank=True,
    )
    action = models.CharField(max_length=160)
    resource_type = models.CharField(max_length=120)
    resource_id = models.CharField(max_length=160, blank=True)
    request_id = models.UUIDField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    objects = AuditManager()
    all_objects = ImmutableAuditQuerySet.as_manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        indexes = [
            models.Index(fields=["business", "created_at"]),
            models.Index(fields=["resource_type", "resource_id"]),
        ]

    def save(self, *args, **kwargs):
        if not self._state.adding:
            raise TypeError("Audit logs are append-only.")
        return super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise TypeError("Audit logs are append-only.")

import uuid
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import PurePosixPath

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models.functions import Lower


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class TenantQuerySet(models.QuerySet):
    def for_business(self, business: Business):
        if business is None:
            raise ValueError("A validated business is required")
        return self.filter(business=business)


class TenantScopeRequired(RuntimeError):
    pass


_unscoped_queries_allowed = ContextVar("unscoped_queries_allowed", default=False)


@contextmanager
def allow_internal_unscoped_queries():
    token = _unscoped_queries_allowed.set(True)
    try:
        yield
    finally:
        _unscoped_queries_allowed.reset(token)


class TenantManager(models.Manager):
    use_in_migrations = True

    def get_queryset(self):
        if _unscoped_queries_allowed.get():
            return TenantQuerySet(self.model, using=self._db)
        raise TenantScopeRequired("Use for_business() or the explicit all_objects manager.")

    def for_business(self, business: Business):
        return TenantQuerySet(self.model, using=self._db).for_business(business)


class TenantGuardedModel(models.Model):
    class Meta:
        abstract = True

    def full_clean(self, *args, **kwargs):
        with allow_internal_unscoped_queries():
            return super().full_clean(*args, **kwargs)


class TenantOwnedModel(TimestampedModel, TenantGuardedModel):
    class Meta:
        abstract = True


class BusinessType(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)

    def __str__(self) -> str:
        return self.name


class Business(TimestampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"
        ARCHIVED = "archived", "Archived"

    class Language(models.TextChoices):
        FRENCH = "fr", "French"
        ENGLISH = "en", "English"
        ARABIC = "ar", "Arabic"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=120, unique=True)
    name = models.CharField(max_length=180)
    legal_name = models.CharField(max_length=220, blank=True)
    business_type = models.ForeignKey(BusinessType, on_delete=models.PROTECT)
    manager_name = models.CharField(max_length=180, blank=True)
    manager_phone = models.CharField(max_length=32, blank=True)
    whatsapp = models.CharField(max_length=32, blank=True)
    email = models.EmailField()
    country = models.CharField(max_length=2, default="MA")
    city = models.CharField(max_length=120, blank=True)
    address = models.TextField(blank=True)
    currency = models.CharField(max_length=3, default="MAD")
    language = models.CharField(max_length=2, choices=Language.choices, default=Language.FRENCH)
    timezone = models.CharField(max_length=64, default="Africa/Casablanca")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=~models.Q(name=""), name="business_name_not_empty"),
            models.CheckConstraint(condition=~models.Q(email=""), name="business_email_not_empty"),
        ]

    def __str__(self) -> str:
        return self.name


def tenant_upload_path(instance: BusinessProfile, filename: str) -> str:
    safe_name = PurePosixPath(filename.replace("\\", "/")).name
    if safe_name in {"", ".", ".."}:
        raise ValueError("A safe filename is required.")
    return f"tenants/{instance.business_id}/profile/{safe_name}"


class BusinessProfile(TenantOwnedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.OneToOneField(Business, on_delete=models.CASCADE, related_name="profile")
    description = models.TextField(blank=True)
    website_url = models.URLField(blank=True)
    logo = models.FileField(upload_to=tenant_upload_path, blank=True)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"


class BusinessLocation(TenantOwnedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="locations")
    name = models.CharField(max_length=140)
    country = models.CharField(max_length=2)
    city = models.CharField(max_length=120)
    address = models.TextField()
    phone = models.CharField(max_length=32, blank=True)
    is_primary = models.BooleanField(default=False)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        constraints = [
            models.UniqueConstraint(fields=["business", "name"], name="location_name_per_business"),
            models.UniqueConstraint(
                fields=["business"],
                condition=models.Q(is_primary=True),
                name="one_primary_location_per_business",
            ),
        ]
        indexes = [models.Index(fields=["business", "created_at"])]


class Permission(TimestampedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=120, unique=True)
    name = models.CharField(max_length=160)
    description = models.TextField(blank=True)


class Role(TenantOwnedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(
        Business, on_delete=models.CASCADE, related_name="roles", null=True, blank=True
    )
    slug = models.SlugField(max_length=80)
    name = models.CharField(max_length=120)
    is_system = models.BooleanField(default=False)
    permissions = models.ManyToManyField(Permission, related_name="roles", blank=True)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        constraints = [
            models.UniqueConstraint(fields=["business", "slug"], name="role_slug_per_business"),
            models.UniqueConstraint(
                fields=["slug"],
                condition=models.Q(business__isnull=True),
                name="global_role_slug_unique",
            ),
        ]


class BusinessMembership(TenantOwnedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"
        REVOKED = "revoked", "Revoked"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="memberships")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="business_memberships"
    )
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="memberships")
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.ACTIVE)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        constraints = [
            models.UniqueConstraint(
                fields=["business", "user"], name="membership_per_business_user"
            )
        ]
        indexes = [models.Index(fields=["business", "user", "status"])]

    def clean(self) -> None:
        super().clean()
        if self.role_id and self.business_id:
            role_business_id = self.role.business_id
            if role_business_id is not None and role_business_id != self.business_id:
                raise ValidationError({"role": "The role belongs to another business."})


class Invitation(TenantOwnedModel):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        EXPIRED = "expired", "Expired"
        REVOKED = "revoked", "Revoked"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.CASCADE, related_name="invitations")
    email = models.EmailField()
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="invitations")
    invited_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="sent_invitations"
    )
    token_hash = models.CharField(max_length=128, unique=True)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    expires_at = models.DateTimeField()
    accepted_at = models.DateTimeField(null=True, blank=True)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        constraints = [
            models.UniqueConstraint(
                Lower("email"),
                "business",
                condition=models.Q(status="pending"),
                name="pending_invitation_email_per_business",
            )
        ]
        indexes = [models.Index(fields=["business", "status", "expires_at"])]

    def clean(self) -> None:
        super().clean()
        if self.role_id and self.business_id:
            role_business_id = self.role.business_id
            if role_business_id is not None and role_business_id != self.business_id:
                raise ValidationError({"role": "The role belongs to another business."})
        if self.invited_by_id and self.business_id:
            inviter_is_member = BusinessMembership.all_objects.filter(
                business_id=self.business_id,
                user_id=self.invited_by_id,
                status=BusinessMembership.Status.ACTIVE,
            ).exists()
            if not inviter_is_member:
                raise ValidationError({"invited_by": "The inviter is not an active member."})

    def save(self, *args, **kwargs):
        self.email = self.email.strip().lower()
        return super().save(*args, **kwargs)

import uuid

from django.core.exceptions import ValidationError
from django.db import models

from apps.tenancy.models import (
    Business,
    TenantGuardedModel,
    TenantManager,
    TenantOwnedModel,
    TimestampedModel,
)


class SubscriptionPlan(TimestampedModel):
    class BillingInterval(models.TextChoices):
        MONTH = "month", "Month"
        YEAR = "year", "Year"

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    slug = models.SlugField(max_length=80, unique=True)
    name = models.CharField(max_length=120)
    price_minor = models.PositiveBigIntegerField()
    currency = models.CharField(max_length=3)
    billing_interval = models.CharField(
        max_length=8, choices=BillingInterval.choices, default=BillingInterval.MONTH
    )
    entitlements = models.JSONField(default=dict, blank=True)
    is_active = models.BooleanField(default=True)


class Subscription(TenantOwnedModel):
    class Status(models.TextChoices):
        TRIALING = "trialing", "Trialing"
        ACTIVE = "active", "Active"
        PAST_DUE = "past_due", "Past due"
        CANCELED = "canceled", "Canceled"
        EXPIRED = "expired", "Expired"

    CURRENT_STATUSES = (Status.TRIALING, Status.ACTIVE, Status.PAST_DUE)

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(Business, on_delete=models.PROTECT, related_name="subscriptions")
    plan = models.ForeignKey(
        SubscriptionPlan, on_delete=models.PROTECT, related_name="subscriptions"
    )
    status = models.CharField(max_length=16, choices=Status.choices)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(null=True, blank=True)
    external_reference = models.CharField(max_length=160, blank=True)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        constraints = [
            models.UniqueConstraint(
                fields=["business"],
                condition=models.Q(status__in=["trialing", "active", "past_due"]),
                name="one_current_subscription_per_business",
            ),
            models.CheckConstraint(
                condition=models.Q(ends_at__isnull=True)
                | models.Q(ends_at__gt=models.F("starts_at")),
                name="subscription_end_after_start",
            ),
        ]
        indexes = [models.Index(fields=["business", "status"])]


class SubscriptionHistory(TenantGuardedModel):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    business = models.ForeignKey(
        Business, on_delete=models.PROTECT, related_name="subscription_history"
    )
    subscription = models.ForeignKey(Subscription, on_delete=models.PROTECT, related_name="history")
    previous_status = models.CharField(max_length=16, blank=True)
    new_status = models.CharField(max_length=16, choices=Subscription.Status.choices)
    details = models.JSONField(default=dict, blank=True)
    occurred_at = models.DateTimeField(auto_now_add=True)

    objects = TenantManager()
    all_objects = models.Manager()

    class Meta:
        base_manager_name = "all_objects"
        default_manager_name = "objects"
        indexes = [models.Index(fields=["business", "occurred_at"])]

    def clean(self) -> None:
        super().clean()
        if self.subscription_id and self.business_id:
            if self.subscription.business_id != self.business_id:
                raise ValidationError(
                    {"subscription": "The subscription belongs to another business."}
                )

import uuid
from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import DatabaseError, IntegrityError, connection, transaction
from django.urls import reverse
from django.utils import timezone

from apps.audit.models import AuditLog
from apps.subscriptions.models import Subscription, SubscriptionHistory, SubscriptionPlan
from apps.tenancy.models import (
    Business,
    BusinessLocation,
    BusinessMembership,
    BusinessType,
    Invitation,
    Permission,
    Role,
    TenantScopeRequired,
)
from apps.tenancy.services import (
    TenantJobEnvelope,
    build_tenant_export_queryset,
    resolve_tenant,
    tenant_media_path,
    validate_job_object,
)

pytestmark = pytest.mark.django_db


@pytest.fixture
def tenant_graph():
    user_model = get_user_model()
    alice = user_model.objects.create_user(email="alice@example.com", password="test-pass")
    bob = user_model.objects.create_user(email="bob@example.com", password="test-pass")
    business_type = BusinessType.objects.create(slug="restaurant", name="Restaurant")
    alpha = Business.objects.create(
        slug="alpha", name="Alpha", business_type=business_type, email="alpha@example.com"
    )
    beta = Business.objects.create(
        slug="beta", name="Beta", business_type=business_type, email="beta@example.com"
    )
    view_location = Permission.objects.create(
        code="business.location.view", name="View business locations"
    )
    view_business = Permission.objects.create(code="business.view", name="View business")
    alpha_role = Role.all_objects.create(business=alpha, slug="viewer", name="Viewer")
    alpha_role.permissions.add(view_location, view_business)
    beta_role = Role.all_objects.create(business=beta, slug="viewer", name="Viewer")
    beta_role.permissions.add(view_location, view_business)
    BusinessMembership.all_objects.create(business=alpha, user=alice, role=alpha_role)
    BusinessMembership.all_objects.create(business=beta, user=bob, role=beta_role)
    alpha_location = BusinessLocation.all_objects.create(
        business=alpha, name="Alpha HQ", country="MA", city="Casablanca", address="A"
    )
    beta_location = BusinessLocation.all_objects.create(
        business=beta, name="Beta HQ", country="MA", city="Rabat", address="B"
    )
    return alice, bob, alpha, beta, alpha_location, beta_location


def test_custom_user_is_the_configured_uuid_identity():
    user_model = get_user_model()
    user = user_model.objects.create_user(email="USER@Example.COM", password="test-pass")

    assert user_model._meta.label == "accounts.CustomUser"
    assert isinstance(user.pk, uuid.UUID)
    assert user.email == "user@example.com"
    direct = user_model(email="DIRECT@Example.COM")
    direct.set_unusable_password()
    direct.save()
    assert direct.email == "direct@example.com"
    with pytest.raises(IntegrityError), transaction.atomic():
        user_model.objects.create_user(email="USER@example.com", password="test-pass")


def test_tenant_owned_default_manager_refuses_unscoped_queries(tenant_graph):
    with pytest.raises(TenantScopeRequired):
        BusinessLocation.objects.all()
    with pytest.raises(TenantScopeRequired):
        AuditLog.objects.all()


def test_resolve_tenant_requires_an_active_membership(tenant_graph):
    alice, _, alpha, beta, *_ = tenant_graph

    assert resolve_tenant(alice, alpha.id).business == alpha
    with pytest.raises(PermissionDenied):
        resolve_tenant(alice, beta.id)


def test_role_from_another_business_is_rejected(tenant_graph):
    alice, _, alpha, beta, *_ = tenant_graph
    foreign_role = Role.all_objects.get(business=beta)
    membership = BusinessMembership(business=alpha, user=alice, role=foreign_role)

    with pytest.raises(ValidationError):
        membership.full_clean()


def test_location_endpoint_hides_manually_substituted_foreign_uuid(client, tenant_graph):
    alice, _, alpha, _, alpha_location, beta_location = tenant_graph
    client.force_login(alice)
    response = client.post(
        reverse("tenant-context"), {"business_slug": alpha.slug}, content_type="application/json"
    )
    assert response.status_code == 200

    own = client.get(reverse("current-business-location", args=[alpha_location.id]))
    foreign = client.get(reverse("current-business-location", args=[beta_location.id]))

    assert own.status_code == 200
    assert own.json()["id"] == str(alpha_location.id)
    assert foreign.status_code == 404


def test_business_id_from_request_body_cannot_override_session_tenant(client, tenant_graph):
    alice, _, alpha, beta, *_ = tenant_graph
    client.force_login(alice)
    response = client.post(
        reverse("tenant-context"),
        {"business_slug": alpha.slug, "business_id": str(beta.id)},
        content_type="application/json",
    )

    assert response.status_code == 200
    assert response.json()["business"]["id"] == str(alpha.id)
    assert client.session["active_business_id"] == str(alpha.id)


def test_business_listing_and_selection_never_expose_foreign_tenant(client, tenant_graph):
    alice, _, alpha, beta, *_ = tenant_graph
    client.force_login(alice)

    listing = client.get(reverse("business-list"))
    foreign_selection = client.post(
        reverse("tenant-context"),
        {"business_slug": beta.slug},
        content_type="application/json",
    )

    assert listing.status_code == 200
    assert [item["id"] for item in listing.json()] == [str(alpha.id)]
    assert foreign_selection.status_code == 403


def test_stale_or_tampered_session_tenant_is_cleared(client, tenant_graph):
    alice, _, _, beta, *_ = tenant_graph
    client.force_login(alice)
    session = client.session
    session["active_business_id"] = str(beta.id)
    session.save()

    response = client.get(reverse("current-business"))

    assert response.status_code == 403
    assert "active_business_id" not in client.session

    session = client.session
    session["active_business_id"] = "not-a-uuid"
    session.save()
    malformed = client.get(reverse("current-business"))
    assert malformed.status_code == 403
    assert "active_business_id" not in client.session


def test_endpoint_requires_explicit_role_permission(client, tenant_graph):
    alice, _, alpha, _, *_ = tenant_graph
    membership = BusinessMembership.all_objects.get(user=alice, business=alpha)
    membership.role.permissions.clear()
    client.force_login(alice)
    session = client.session
    session["active_business_id"] = str(alpha.id)
    session.save()

    assert client.get(reverse("current-business-locations")).status_code == 403


def test_exports_files_and_jobs_remain_tenant_scoped(tenant_graph):
    _, _, alpha, beta, alpha_location, beta_location = tenant_graph

    exported = build_tenant_export_queryset(BusinessLocation, alpha)
    assert list(exported) == [alpha_location]
    assert tenant_media_path(alpha.id, "logos", "../brand.svg").startswith(
        f"tenants/{alpha.id}/logos/"
    )
    assert ".." not in tenant_media_path(alpha.id, "logos", "..\\brand.svg")
    with pytest.raises(ValueError):
        tenant_media_path(alpha.id, "../foreign", "brand.svg")

    envelope = TenantJobEnvelope(business_id=alpha.id)
    assert validate_job_object(BusinessLocation, envelope, alpha_location.id) == alpha_location
    with pytest.raises(PermissionDenied):
        validate_job_object(BusinessLocation, envelope, beta_location.id)
    with pytest.raises(PermissionDenied):
        validate_job_object(BusinessLocation, envelope, "not-a-uuid")
    with pytest.raises(ValueError):
        TenantJobEnvelope(business_id="not-a-uuid")


def test_only_one_current_subscription_is_allowed(tenant_graph):
    _, _, alpha, *_ = tenant_graph
    plan = SubscriptionPlan.objects.create(
        slug="professional", name="Professional", price_minor=4900, currency="EUR"
    )
    Subscription.all_objects.create(
        business=alpha,
        plan=plan,
        status=Subscription.Status.ACTIVE,
        starts_at=timezone.now(),
        ends_at=timezone.now() + timedelta(days=30),
    )

    with pytest.raises(IntegrityError):
        Subscription.all_objects.create(
            business=alpha,
            plan=plan,
            status=Subscription.Status.TRIALING,
            starts_at=timezone.now(),
            ends_at=timezone.now() + timedelta(days=7),
        )


def test_cross_tenant_relationship_validation(tenant_graph):
    alice, _, alpha, beta, *_ = tenant_graph
    alpha_role = Role.all_objects.get(business=alpha)
    beta_role = Role.all_objects.get(business=beta)
    beta_plan = SubscriptionPlan.objects.create(
        slug="beta-plan", name="Beta plan", price_minor=100, currency="MAD"
    )
    beta_subscription = Subscription.all_objects.create(
        business=beta,
        plan=beta_plan,
        status=Subscription.Status.ACTIVE,
        starts_at=timezone.now(),
    )
    invitation = Invitation(
        business=beta,
        email="invitee@example.com",
        role=alpha_role,
        invited_by=alice,
        token_hash="hash",
        expires_at=timezone.now() + timedelta(days=1),
    )
    history = SubscriptionHistory(
        business=alpha,
        subscription=beta_subscription,
        new_status=Subscription.Status.ACTIVE,
    )
    foreign_inviter = Invitation(
        business=beta,
        email="foreign-inviter@example.com",
        role=beta_role,
        invited_by=alice,
        token_hash="foreign-inviter-hash",
        expires_at=timezone.now() + timedelta(days=1),
    )

    with pytest.raises(ValidationError):
        invitation.full_clean()
    with pytest.raises(ValidationError):
        history.full_clean()
    with pytest.raises(ValidationError):
        foreign_inviter.full_clean()

    with pytest.raises(IntegrityError), transaction.atomic():
        BusinessMembership.all_objects.create(
            business=alpha, user=tenant_graph[1], role=Role.all_objects.get(business=beta)
        )
    with pytest.raises(IntegrityError), transaction.atomic():
        Invitation.all_objects.create(
            business=beta,
            email="database-guard@example.com",
            role=alpha_role,
            invited_by=alice,
            token_hash="database-guard-hash",
            expires_at=timezone.now() + timedelta(days=1),
        )
    with pytest.raises(IntegrityError), transaction.atomic():
        Invitation.all_objects.create(
            business=beta,
            email="database-inviter-guard@example.com",
            role=beta_role,
            invited_by=alice,
            token_hash="database-inviter-guard-hash",
            expires_at=timezone.now() + timedelta(days=1),
        )
    with pytest.raises(IntegrityError), transaction.atomic():
        SubscriptionHistory.all_objects.create(
            business=alpha,
            subscription=beta_subscription,
            new_status=Subscription.Status.ACTIVE,
        )


def test_audit_log_is_append_only_in_postgresql(tenant_graph):
    alice, _, alpha, *_ = tenant_graph
    log = AuditLog.all_objects.create(
        business=alpha,
        actor=alice,
        action="business.viewed",
        resource_type="business",
        resource_id=str(alpha.id),
    )

    with pytest.raises(TypeError):
        log.delete()
    with pytest.raises(DatabaseError), transaction.atomic():
        with connection.cursor() as cursor:
            cursor.execute(
                "UPDATE audit_auditlog SET action = %s WHERE id = %s",
                ["tampered", log.id],
            )

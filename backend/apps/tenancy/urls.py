from django.urls import path

from .views import (
    BusinessListView,
    CurrentBusinessLocationDetailView,
    CurrentBusinessLocationListView,
    CurrentBusinessView,
    TenantContextView,
)

urlpatterns = [
    path("businesses/", BusinessListView.as_view(), name="business-list"),
    path("tenant-context/", TenantContextView.as_view(), name="tenant-context"),
    path("businesses/current/", CurrentBusinessView.as_view(), name="current-business"),
    path(
        "businesses/current/locations/",
        CurrentBusinessLocationListView.as_view(),
        name="current-business-locations",
    ),
    path(
        "businesses/current/locations/<uuid:location_id>/",
        CurrentBusinessLocationDetailView.as_view(),
        name="current-business-location",
    ),
]

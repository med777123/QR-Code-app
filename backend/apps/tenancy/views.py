from django.shortcuts import get_object_or_404
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import BusinessLocation, BusinessMembership
from .permissions import HasTenantPermission
from .serializers import (
    BusinessLocationSerializer,
    BusinessSerializer,
    TenantContextResponseSerializer,
    TenantSelectionSerializer,
)
from .services import select_tenant_by_slug


class BusinessListView(GenericAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = BusinessSerializer

    @extend_schema(operation_id="business_list", responses=BusinessSerializer(many=True))
    def get(self, request):
        businesses = [
            membership.business
            for membership in BusinessMembership.all_objects.select_related("business")
            .filter(
                user=request.user,
                status=BusinessMembership.Status.ACTIVE,
                business__status="active",
            )
            .order_by("business__name")
        ]
        return Response(BusinessSerializer(businesses, many=True).data)


class TenantContextView(GenericAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = TenantSelectionSerializer

    @extend_schema(
        operation_id="tenant_context_select",
        request=TenantSelectionSerializer,
        responses=TenantContextResponseSerializer,
    )
    def post(self, request):
        serializer = TenantSelectionSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        context = select_tenant_by_slug(request.user, serializer.validated_data["business_slug"])
        request.session["active_business_id"] = str(context.business.id)
        return Response(
            {"business": BusinessSerializer(context.business).data}, status=status.HTTP_200_OK
        )


class CurrentBusinessView(GenericAPIView):
    permission_classes = [IsAuthenticated, HasTenantPermission]
    permission_code = "business.view"
    serializer_class = BusinessSerializer

    @extend_schema(operation_id="current_business_retrieve", responses=BusinessSerializer)
    def get(self, request):
        return Response(BusinessSerializer(request.tenant.business).data)


class CurrentBusinessLocationListView(GenericAPIView):
    permission_classes = [IsAuthenticated, HasTenantPermission]
    permission_code = "business.location.view"
    serializer_class = BusinessLocationSerializer

    @extend_schema(
        operation_id="current_business_location_list",
        responses=BusinessLocationSerializer(many=True),
    )
    def get(self, request):
        locations = BusinessLocation.objects.for_business(request.tenant.business).order_by("name")
        return Response(BusinessLocationSerializer(locations, many=True).data)


class CurrentBusinessLocationDetailView(GenericAPIView):
    permission_classes = [IsAuthenticated, HasTenantPermission]
    permission_code = "business.location.view"
    serializer_class = BusinessLocationSerializer

    @extend_schema(
        operation_id="current_business_location_retrieve",
        responses=BusinessLocationSerializer,
    )
    def get(self, request, location_id):
        location = get_object_or_404(
            BusinessLocation.objects.for_business(request.tenant.business), pk=location_id
        )
        return Response(BusinessLocationSerializer(location).data)

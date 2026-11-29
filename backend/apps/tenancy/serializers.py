from rest_framework import serializers

from .models import Business, BusinessLocation


class BusinessSerializer(serializers.ModelSerializer):
    class Meta:
        model = Business
        fields = (
            "id",
            "slug",
            "name",
            "legal_name",
            "email",
            "country",
            "city",
            "currency",
            "language",
            "timezone",
            "status",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class BusinessLocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = BusinessLocation
        fields = (
            "id",
            "name",
            "country",
            "city",
            "address",
            "phone",
            "is_primary",
            "created_at",
            "updated_at",
        )
        read_only_fields = fields


class TenantSelectionSerializer(serializers.Serializer):
    business_slug = serializers.SlugField(max_length=120)


class TenantContextResponseSerializer(serializers.Serializer):
    business = BusinessSerializer(read_only=True)

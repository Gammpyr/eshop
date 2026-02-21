from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from eshop.models import Product, Supplier

from . import serializers
from .permissions import IsStaffAndActive


class SupplierViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.SupplierSerializer
    queryset = Supplier.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["country"]
    permission_classes = [
        IsAuthenticated,
        IsStaffAndActive,
    ]


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.ProductSerializer
    queryset = Product.objects.all()
    permission_classes = [
        IsAuthenticated,
        IsStaffAndActive,
    ]

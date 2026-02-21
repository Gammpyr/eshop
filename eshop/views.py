from django.shortcuts import render
from rest_framework import viewsets, permissions

from eshop.models import Supplier, Contact, Product
from . import serializers

#проверить имеют ли доступ только авторизованные

class SupplierViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.SupplierSerializer
    queryset = Supplier.objects.all()


class ContactViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.ContactSerializer
    queryset = Contact.objects.all()


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.ProductSerializer
    queryset = Product.objects.all()


from rest_framework import serializers

from eshop.models import Supplier, Contact, Product


class SupplierSerializer(serializers.ModelSerializer):

    def create(self, validated_data):

        products = validated_data.pop('products', [])
        supplier = Supplier.objects.create(**validated_data)
        if products:
            supplier.products.set(products)
        if supplier.supplier:
            supplier.level = supplier.supplier.level + 1

        supplier.save()
        return supplier

    class Meta:
        model = Supplier
        fields = '__all__'


class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'
from rest_framework import serializers

from eshop.models import Supplier, Product


class SupplierSerializer(serializers.ModelSerializer):

    def create(self, validated_data):

        products = validated_data.pop('products', [])
        supplier = Supplier(**validated_data)

        if products:
            supplier.products.set(products)

        if supplier.supplier:
            supplier.level = supplier.supplier.level + 1

        supplier.save()
        return supplier

    class Meta:
        model = Supplier
        fields = '__all__'
        read_only_fields = ('debt', )


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

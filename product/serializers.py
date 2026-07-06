from rest_framework import serializers

from product.models import Product


class ProductsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            "id",
            "name", "description",
            "price", "category",
            "created_at"
        )
        read_only_fields = ('created_at', "id")
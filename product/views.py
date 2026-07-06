from django.core.serializers import serialize
from rest_framework.decorators import action
from django.shortcuts import render
from rest_framework import status
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
# from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet

from product.models import Product
from product.serializers import ProductsSerializer


# Create your views here.

class ProductModelViewSerilalizers(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductsSerializer

    filter_backends = [SearchFilter,OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['price']
    permission_classes = [IsAuthenticated]

    @action(methods=['put'], url_path='/update',detail=True)
    def project_update(self, request, pk=None):
        product = Product.objects.filter(project_id=pk)
        serializer = ProductsSerializer(product, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)



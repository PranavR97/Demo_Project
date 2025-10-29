from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Product, Order, ExchangeRate
from .serializers import ProductSerializer, OrderSerializer, ExchangeRateSerializer
from django.db.models import Sum, Count
import requests
from django.conf import settings

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("id")
    serializer_class = ProductSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all().order_by("-created_at")
    serializer_class = OrderSerializer

class ExchangeRateViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ExchangeRate.objects.all().order_by("-fetched_at")
    serializer_class = ExchangeRateSerializer

# Simple report endpoint
@api_view(["GET"])
def sales_report(request):
    """
    Returns sales aggregation: total quantity per product.
    """
    qs = Order.objects.values("product__id", "product__name").annotate(total_qty=Sum("quantity")).order_by("-total_qty")
    data = [{"product_id": item["product__id"], "product_name": item["product__name"], "total_qty": item["total_qty"]} for item in qs]
    return Response(data)
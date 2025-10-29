from django.urls import path, include
from rest_framework import routers
from django.shortcuts import render
from .views import ProductViewSet, OrderViewSet, ExchangeRateViewSet, sales_report

router = routers.DefaultRouter()
router.register(r"products", ProductViewSet, basename="product")
router.register(r"orders", OrderViewSet, basename="order")
router.register(r"exchange-rates", ExchangeRateViewSet, basename="exchange-rate")

urlpatterns = [
    path("api/", include(router.urls)),
    path("api/reports/sales/", sales_report, name="sales-report"),
    path("report/", lambda request: render(request, "sales_report.html"), name="sales-report-page"),
    # path("report/", sales_report_page, name="sales_report_page"),
]




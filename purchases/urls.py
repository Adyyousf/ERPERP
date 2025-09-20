"""
Purchases app URLs.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('purchases', views.PurchaseViewSet)
router.register('purchase-items', views.PurchaseItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('purchases/next-number/', views.NextPurchaseNumberView.as_view(), name='next-purchase-number'),
]
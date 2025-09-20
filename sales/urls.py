"""
Sales app URLs.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('bills', views.BillViewSet)
router.register('bill-items', views.BillItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('bills/next-number/', views.NextBillNumberView.as_view(), name='next-bill-number'),
]
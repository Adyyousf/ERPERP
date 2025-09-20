"""
Inventory app URLs.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('items', views.ItemViewSet)
router.register('inventory', views.InventoryViewSet)
router.register('stock-movements', views.StockMovementViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('inventory/low-stock/', views.LowStockItemsView.as_view(), name='low-stock-items'),
]
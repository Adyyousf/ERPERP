"""
Purchase management models for the ERP system.
"""

from django.db import models
from django.conf import settings
from decimal import Decimal
from core.models import BaseModel
from vendors.models import Vendor
from inventory.models import Item


class Purchase(BaseModel):
    """
    Purchase Order model.
    """
    
    purchase_number = models.CharField(max_length=50, unique=True)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='purchases')
    total = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, 
                                   related_name='purchases')
    
    class Meta:
        db_table = 'purchases'
        verbose_name = 'Purchase'
        verbose_name_plural = 'Purchases'
        ordering = ['-purchase_date']
    
    def __str__(self):
        return f"{self.purchase_number} - {self.vendor.name}"


class PurchaseItem(BaseModel):
    """
    Individual items in a purchase order.
    """
    
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE, related_name='purchase_items')
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='purchase_items')
    quantity = models.IntegerField()
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'purchase_items'
        verbose_name = 'Purchase Item'
        verbose_name_plural = 'Purchase Items'
        unique_together = ['purchase', 'item']
    
    def __str__(self):
        return f"{self.purchase.purchase_number} - {self.item.name}"

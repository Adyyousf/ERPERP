"""
Inventory management models for the ERP system.
"""

from django.db import models
from django.conf import settings
from decimal import Decimal
from core.models import BaseModel


class Item(BaseModel):
    """
    Product/Item model for the inventory system.
    """
    
    code = models.CharField(max_length=50, unique=True, help_text="Unique item code")
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal('18.00'), 
                                   help_text="GST rate in percentage")
    unit = models.CharField(max_length=20, default='pcs')
    low_stock_threshold = models.IntegerField(default=10)
    
    class Meta:
        db_table = 'items'
        verbose_name = 'Item'
        verbose_name_plural = 'Items'
        ordering = ['name']
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    @property
    def current_stock(self):
        """Get current stock quantity."""
        try:
            return self.inventory.quantity
        except Inventory.DoesNotExist:
            return 0
    
    @property
    def is_low_stock(self):
        """Check if item is running low on stock."""
        return self.current_stock <= self.low_stock_threshold


class Inventory(BaseModel):
    """
    Inventory tracking model.
    """
    
    item = models.OneToOneField(Item, on_delete=models.CASCADE, related_name='inventory')
    quantity = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'inventory'
        verbose_name = 'Inventory'
        verbose_name_plural = 'Inventory'
    
    def __str__(self):
        return f"{self.item.name} - {self.quantity} {self.item.unit}"


class StockMovement(BaseModel):
    """
    Stock movement tracking for audit purposes.
    """
    
    MOVEMENT_TYPES = [
        ('purchase', 'Purchase'),
        ('sale', 'Sale'),
        ('adjustment', 'Adjustment'),
    ]
    
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='stock_movements')
    type = models.CharField(max_length=20, choices=MOVEMENT_TYPES)
    quantity = models.IntegerField()
    reason = models.CharField(max_length=200, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, 
                                   related_name='stock_movements')
    
    class Meta:
        db_table = 'stock_movements'
        verbose_name = 'Stock Movement'
        verbose_name_plural = 'Stock Movements'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.item.name} - {self.type} - {self.quantity}"

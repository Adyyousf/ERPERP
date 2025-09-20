"""
Sales management models for the ERP system.
"""

from django.db import models
from django.conf import settings
from decimal import Decimal
from core.models import BaseModel
from customers.models import Customer
from inventory.models import Item


class Bill(BaseModel):
    """
    Sales Bill/Invoice model.
    """
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ]
    
    bill_number = models.CharField(max_length=50, unique=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='bills')
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    gst_amount = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    bill_date = models.DateTimeField(auto_now_add=True)
    due_date = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, 
                                   related_name='bills')
    
    class Meta:
        db_table = 'bills'
        verbose_name = 'Bill'
        verbose_name_plural = 'Bills'
        ordering = ['-bill_date']
    
    def __str__(self):
        return f"{self.bill_number} - {self.customer.name}"


class BillItem(BaseModel):
    """
    Individual items in a bill.
    """
    
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, related_name='bill_items')
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='bill_items')
    quantity = models.IntegerField()
    rate = models.DecimalField(max_digits=10, decimal_places=2)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'bill_items'
        verbose_name = 'Bill Item'
        verbose_name_plural = 'Bill Items'
        unique_together = ['bill', 'item']
    
    def __str__(self):
        return f"{self.bill.bill_number} - {self.item.name}"

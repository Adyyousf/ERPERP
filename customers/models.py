"""
Customer management models for the ERP system.
"""

from django.db import models
from core.models import BaseModel


class Customer(BaseModel):
    """
    Customer model for the ERP system.
    """
    
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    gstin = models.CharField(max_length=15, blank=True, verbose_name="GSTIN",
                           help_text="Goods and Services Tax Identification Number")
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pin_code = models.CharField(max_length=10, blank=True)
    
    class Meta:
        db_table = 'customers'
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def full_address(self):
        """Get formatted full address."""
        address_parts = [self.address, self.city, self.state, self.pin_code]
        return ', '.join(filter(None, address_parts))

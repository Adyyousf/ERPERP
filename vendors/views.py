from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Vendor

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    permission_classes = [IsAuthenticated]


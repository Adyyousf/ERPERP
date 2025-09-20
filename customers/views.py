from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Customer

class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    permission_classes = [IsAuthenticated]


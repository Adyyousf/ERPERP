"""
Core app views for user management and dashboard.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from django.db.models import Count, Sum, F
from .serializers import UserSerializer, UserCreateSerializer, DashboardStatsSerializer

User = get_user_model()


class UserViewSet(viewsets.ModelViewSet):
    """ViewSet for managing users."""
    
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return UserCreateSerializer
        return UserSerializer


class CurrentUserView(APIView):
    """View to get current authenticated user details."""
    
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class DashboardStatsView(APIView):
    """View to get dashboard statistics."""
    
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        from customers.models import Customer
        from vendors.models import Vendor
        from inventory.models import Item
        from sales.models import Bill
        from purchases.models import Purchase
        
        # Calculate statistics
        stats = {
            'total_customers': Customer.objects.count(),
            'total_vendors': Vendor.objects.count(),
            'total_items': Item.objects.count(),
            'total_bills': Bill.objects.count(),
            'total_purchases': Purchase.objects.count(),
            'low_stock_items': Item.objects.filter(
                inventory__quantity__lte=F('low_stock_threshold')
            ).count(),
            'pending_bills': Bill.objects.filter(status='pending').count(),
            'total_revenue': Bill.objects.filter(status='paid').aggregate(
                total=Sum('total')
            )['total'] or 0,
        }
        
        serializer = DashboardStatsSerializer(stats)
        return Response(serializer.data)

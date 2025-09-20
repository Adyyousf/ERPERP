from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Purchase, PurchaseItem

class PurchaseViewSet(viewsets.ModelViewSet):
    queryset = Purchase.objects.all()
    permission_classes = [IsAuthenticated]

class PurchaseItemViewSet(viewsets.ModelViewSet):
    queryset = PurchaseItem.objects.all()
    permission_classes = [IsAuthenticated]

class NextPurchaseNumberView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({"purchaseNumber": "PUR-001"})


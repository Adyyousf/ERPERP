from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Bill, BillItem

class BillViewSet(viewsets.ModelViewSet):
    queryset = Bill.objects.all()
    permission_classes = [IsAuthenticated]

class BillItemViewSet(viewsets.ModelViewSet):
    queryset = BillItem.objects.all()
    permission_classes = [IsAuthenticated]

class NextBillNumberView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({"billNumber": "INV-001"})


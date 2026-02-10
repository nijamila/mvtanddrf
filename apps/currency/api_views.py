from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Currency, UserCurrencyRate
from .serializers import CurrencySerializer, UserCurrencyRateSerializer

class CurrencyViewSet(viewsets.ModelViewSet):
    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer
    permission_classes = [permissions.IsAuthenticated]

class UserCurrencyRateViewSet(viewsets.ModelViewSet):
    serializer_class = UserCurrencyRateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return UserCurrencyRate.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

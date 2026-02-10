from decimal import Decimal
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Income, Expense, Transfer
from .serializers import IncomeSerializer, ExpenseSerializer, TransferSerializer
from apps.currency.utils import get_conversion_rate

class IncomeViewSet(viewsets.ModelViewSet):
    serializer_class = IncomeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Income.objects.filter(user=self.request.user).order_by('-date')

    def perform_create(self, serializer):
        income = serializer.save(user=self.request.user)
        wallet = income.wallet
        wallet.balance += income.amount
        wallet.save()

class ExpenseViewSet(viewsets.ModelViewSet):
    serializer_class = ExpenseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user).order_by('-date')

    def perform_create(self, serializer):
        expense = serializer.save(user=self.request.user)
        wallet = expense.wallet

        # Currency conversion if needed
        if hasattr(expense, 'currency') and expense.currency != wallet.currency:
            rate = Decimal(get_conversion_rate(expense.currency.code, wallet.currency.code))
            wallet.balance -= expense.amount * rate
        else:
            wallet.balance -= expense.amount

        wallet.save()

class TransferViewSet(viewsets.ModelViewSet):
    serializer_class = TransferSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Transfer.objects.filter(user=self.request.user).order_by('-date')

    def perform_create(self, serializer):
        transfer = serializer.save(user=self.request.user)
        from_wallet = transfer.from_wallet
        to_wallet = transfer.to_wallet
        amount = transfer.amount

        if from_wallet.currency == to_wallet.currency:
            from_wallet.balance -= amount
            to_wallet.balance += amount
        else:
            rate = Decimal(get_conversion_rate(from_wallet.currency.code, to_wallet.currency.code))
            from_wallet.balance -= amount
            to_wallet.balance += amount * rate

        from_wallet.save()
        to_wallet.save()

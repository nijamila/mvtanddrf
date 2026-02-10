from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from datetime import date, timedelta, datetime
from decimal import Decimal

from apps.wallets.models import Wallet
from apps.reports.utils import get_category_summary
from apps.currency.utils import get_conversion_rate

class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        currency_code = request.GET.get('currency', 'UZS')
        report_type = request.GET.get('report_type', 'all')
        start_date_str = request.GET.get('start_date')
        end_date_str = request.GET.get('end_date')

        today = date.today()
        start_date = end_date = None

        if report_type == 'daily':
            start_date = end_date = today
        elif report_type == 'weekly':
            start_date = today - timedelta(days=today.weekday())
            end_date = today
        elif report_type == 'monthly':
            start_date = today.replace(day=1)
            end_date = today
        elif report_type == 'custom' and start_date_str and end_date_str:
            try:
                start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
                end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
            except ValueError:
                start_date = end_date = None

        wallets = Wallet.objects.filter(user=request.user)
        balance = sum(
            Decimal(w.balance) * Decimal(get_conversion_rate(w.currency.code, currency_code))
            for w in wallets
        )

        category_data = get_category_summary(request.user, currency_code, start_date, end_date)
        total_income = sum(category_data['income'].values())
        total_expense = sum(category_data['expense'].values())

        return Response({
            'wallets': [{'id': w.id, 'name': w.name, 'balance': float(w.balance), 'currency': w.currency.code} for w in wallets],
            'balance': float(balance),
            'total_income': float(total_income),
            'total_expense': float(total_expense),
            'currency': currency_code,
            'income_by_category': category_data['income'],
            'expense_by_category': category_data['expense'],
            'report_type': report_type,
            'start_date': start_date.isoformat() if start_date else None,
            'end_date': end_date.isoformat() if end_date else None
        })

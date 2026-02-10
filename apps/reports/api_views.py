from datetime import date, timedelta
from apps.transactions.models import Income, Expense
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from datetime import datetime
from apps.reports.utils import get_category_summary
from django.db.models import Sum


class ReportAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        period = request.GET.get('period')
        currency = request.GET.get('currency', 'UZS')
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')

        today = date.today()

        incomes = Income.objects.filter(user=user, wallet__currency__code=currency)
        expenses = Expense.objects.filter(user=user, wallet__currency__code=currency)

        if period == 'today':
            incomes = incomes.filter(date=today)
            expenses = expenses.filter(date=today)
        elif period == 'week':
            week_start = today - timedelta(days=today.weekday())
            week_end = week_start + timedelta(days=6)
            incomes = incomes.filter(date__gte=week_start, date__lte=week_end)
            expenses = expenses.filter(date__gte=week_start, date__lte=week_end)
        elif period == 'month':
            incomes = incomes.filter(date__month=today.month, date__year=today.year)
            expenses = expenses.filter(date__month=today.month, date__year=today.year)
        elif period == 'custom' and start_date and end_date:
            incomes = incomes.filter(date__gte=start_date, date__lte=end_date)
            expenses = expenses.filter(date__gte=start_date, date__lte=end_date)

        income_total = incomes.aggregate(total_sum=Sum('amount'))['total_sum'] or 0
        expense_total = expenses.aggregate(total_sum=Sum('amount'))['total_sum'] or 0
        balance = income_total - expense_total

        transactions = sorted(
            list(incomes.values('id', 'wallet__name', 'category__name', 'amount', 'date', 'description', 'photo')) +
            list(expenses.values('id', 'wallet__name', 'category__name', 'amount', 'date', 'description', 'photo')),
            key=lambda x: x['date'],
            reverse=True
        )

        data = {
            'transactions': transactions,
            'income_total': income_total,
            'expense_total': expense_total,
            'balance': balance,
            'currency': currency,
            'period': period or 'today',
            'start_date': start_date,
            'end_date': end_date,
        }

        return Response(data)


class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        currency = request.GET.get('currency', 'UZS')
        report_type = request.GET.get('report_type', 'all')
        start_date_str = request.GET.get('start_date')
        end_date_str = request.GET.get('end_date')

        start_date = end_date = None
        today = datetime.today().date()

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

        data = get_category_summary(request.user, currency, start_date, end_date)
        data['report_type'] = report_type
        data['start_date'] = start_date
        data['end_date'] = end_date

        return Response(data)

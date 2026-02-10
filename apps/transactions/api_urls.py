from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import IncomeViewSet, ExpenseViewSet, TransferViewSet

router = DefaultRouter()
router.register(r'incomes', IncomeViewSet, basename='api-income')
router.register(r'expenses', ExpenseViewSet, basename='api-expense')
router.register(r'transfers', TransferViewSet, basename='api-transfer')

urlpatterns = [
    path('api/', include(router.urls)),
]

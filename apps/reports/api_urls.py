from django.urls import path
from .api_views import ReportAPIView, DashboardAPIView

urlpatterns = [
    path('report/', ReportAPIView.as_view(), name='report-api'),
    path('dashboard/', DashboardAPIView.as_view(), name='dashboard-api'),
]

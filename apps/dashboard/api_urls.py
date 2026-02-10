from django.urls import path
from .api_views import DashboardAPIView

urlpatterns = [
    path('api/dashboard/', DashboardAPIView.as_view(), name='api-dashboard'),
]

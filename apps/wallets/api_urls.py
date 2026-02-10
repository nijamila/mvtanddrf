from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import WalletViewSet

router = DefaultRouter()
router.register(r'wallets', WalletViewSet, basename='wallet')

urlpatterns = [
    path('api/', include(router.urls)),
]

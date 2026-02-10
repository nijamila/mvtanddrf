from rest_framework.routers import DefaultRouter
from .api_views import CurrencyViewSet, UserCurrencyRateViewSet

router = DefaultRouter()
router.register(r'currencies', CurrencyViewSet, basename='currency')
router.register(r'user-rates', UserCurrencyRateViewSet, basename='usercurrencyrate')

urlpatterns = router.urls

from django.urls import path
from .api_views import (
    SignupStep1APIView,
    VerifyPhoneAPIView,
    SignupStep2APIView,
    LoginAPIView,
    LogoutAPIView
)

urlpatterns = [
    path('signup/', SignupStep1APIView.as_view(), name='api_signup_step1'),
    path('verify-phone/<int:user_id>/', VerifyPhoneAPIView.as_view(), name='api_verify_phone'),
    path('signup/complete/<int:id>/', SignupStep2APIView.as_view(), name='api_signup_step2'),
    path('login/', LoginAPIView.as_view(), name='api_login'),
    path('logout/', LogoutAPIView.as_view(), name='api_logout'),
]

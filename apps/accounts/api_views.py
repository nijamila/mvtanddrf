from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import login, logout, authenticate
from .serializers import (
    SignupSerializer,
    CompleteSignupSerializer,
    UserLoginSerializer,
    PhoneVerificationSerializer
)
from .models import User, PhoneVerification
from .utils import send_phone_code



class SignupStep1APIView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        phone = request.data.get('phone')
        if not phone:
            return Response({"error": "Phone number is required"}, status=status.HTTP_400_BAD_REQUEST)

        user, created = User.objects.get_or_create(phone=phone)
        if created:
            user.phone_verified = False
            user.save()
            PhoneVerification.objects.create(user=user)

        send_phone_code(user)
        return Response({"user_id": user.id, "message": "Verification code sent"}, status=status.HTTP_201_CREATED)



class VerifyPhoneAPIView(generics.GenericAPIView):
    serializer_class = PhoneVerificationSerializer
    permission_classes = [AllowAny]

    def post(self, request, user_id):
        user = User.objects.get(id=user_id)
        phone_verif, _ = PhoneVerification.objects.get_or_create(user=user)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        if serializer.validated_data['code'] == phone_verif.code:
            phone_verif.verified = True
            phone_verif.save()
            user.phone_verified = True
            user.save()
            return Response({"message": "Phone verified"}, status=status.HTTP_200_OK)
        return Response({"error": "Invalid code"}, status=status.HTTP_400_BAD_REQUEST)


class SignupStep2APIView(generics.RetrieveUpdateAPIView):
    serializer_class = CompleteSignupSerializer
    permission_classes = [AllowAny]
    queryset = User.objects.all()
    lookup_field = 'id'

    def update(self, request, *args, **kwargs):
        user = self.get_object()
        if not user.phone_verified:
            return Response({"error": "Phone not verified"}, status=status.HTTP_400_BAD_REQUEST)
        serializer = self.get_serializer(user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        login(request, user)
        return Response({"message": "Signup completed, user logged in"}, status=status.HTTP_200_OK)


class LoginAPIView(generics.GenericAPIView):
    serializer_class = UserLoginSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        login(request, user)
        return Response({"message": "Logged in successfully"}, status=status.HTTP_200_OK)


class LogoutAPIView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)
        return Response({"message": "Logged out successfully"}, status=status.HTTP_200_OK)

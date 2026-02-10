from rest_framework import serializers
from .models import Currency, UserCurrencyRate

class CurrencySerializer(serializers.ModelSerializer):
    class Meta:
        model = Currency
        fields = ['id', 'code', 'name']

class UserCurrencyRateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserCurrencyRate
        fields = ['id', 'user', 'from_currency', 'to_currency', 'rate']

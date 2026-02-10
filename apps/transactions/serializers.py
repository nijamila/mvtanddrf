from rest_framework import serializers
from .models import Income, Expense, Transfer
from apps.wallets.models import Wallet
from apps.categories.models import Category


class TransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transfer
        fields = ['id', 'from_wallet', 'to_wallet', 'amount', 'date', 'description']

    def validate(self, data):
        if data['from_wallet'] == data['to_wallet']:
            raise serializers.ValidationError("From and To wallets must be different")
        return data


class IncomeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Income
        fields = ['id', 'wallet', 'category', 'amount', 'date', 'description', 'photo']

    def validate_wallet(self, value):
        user = self.context['request'].user
        if value.user != user:
            raise serializers.ValidationError("This wallet does not belong to you")
        return value

    def validate_category(self, value):
        user = self.context['request'].user
        if value.user != user or value.type != 'income':
            raise serializers.ValidationError("Invalid category for this user or type")
        return value


class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense
        fields = ['id', 'wallet', 'category', 'amount', 'date', 'description', 'photo']

    def validate_wallet(self, value):
        user = self.context['request'].user
        if value.user != user:
            raise serializers.ValidationError("This wallet does not belong to you")
        return value

    def validate_category(self, value):
        user = self.context['request'].user
        if value.user != user or value.type != 'expense':
            raise serializers.ValidationError("Invalid category for this user or type")
        return value

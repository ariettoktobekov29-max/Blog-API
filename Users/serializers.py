from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import CustomUser


class UserBaseSerializer(serializers.Serializer):
    email = serializers.EmailField(max_length=150)
    password = serializers.CharField(write_only=True , max_length=8)


class RegisterValidateSerializer(UserBaseSerializer):
    def validate_email(self, email):
        normalized_email = email.strip().lower()
        if CustomUser.objects.filter(email__iexact=normalized_email).exists():
            raise ValidationError("User уже существует!")
        return normalized_email


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["email"] = user.email
        token["is_staff"] = user.is_staff
        return token
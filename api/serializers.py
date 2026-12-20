
from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )
    company_name = serializers.CharField(max_length=255)
    email = serializers.EmailField()


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)


class KBQuerySerializer(serializers.Serializer):
    search = serializers.CharField(
        required=True,
        allow_blank=False
    )

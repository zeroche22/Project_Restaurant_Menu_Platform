from rest_framework import serializers
from django.contrib.auth import get_user_model
from email_validator import validate_email, EmailNotValidError

User = get_user_model()

class RegisterSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=33)
    email = serializers.CharField()
    first_name = serializers.CharField(max_length=33, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=33, required=False, allow_blank=True)
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("A user with this username already exists")
        return value

    def validate_email(self, value):
        try:
            valid = validate_email(value, check_deliverability=False)
            email = valid.normalized
        except EmailNotValidError as e:
            raise serializers.ValidationError(f"Email is invalid: {str(e)}")

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError("A user with this email already exists")
        return email

    def validate(self, data):
        if data['password'] != data['password2']:
            raise serializers.ValidationError("Passwords do not match")
        if len(data['password']) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters")
        return data

    def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

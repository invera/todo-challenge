from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Task

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ("username", "email", "password")
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ("id", "content", "is_completed", "created_at", "updated_at")
        read_only_fields = ("id", "created_at", "updated_at")

def validate_content(self, value):
    if not value or not value.strip():
        raise serializers.ValidationError("Content cannot be blank.")
    return value.strip()
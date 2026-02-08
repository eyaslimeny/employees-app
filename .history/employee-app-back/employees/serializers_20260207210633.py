from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'email', 'name', 'is_active']

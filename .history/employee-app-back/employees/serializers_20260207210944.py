from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User, Employee

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'name', 'is_active']

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = ['id', 'name', 'position', 'email', 'created_at', 'updated_at']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    name = serializers.CharField(required=True)
    position = serializers.CharField(required=True)

    class Meta:
        model = User
        fields = ['email', 'password', 'name', 'position']

    def create(self, validated_data):
        position = validated_data.pop('position')
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            name=validated_data['name']
        )
        # Créer automatiquement l'employé associé
        Employee.objects.create(
            user=user,
            name=validated_data['name'],
            position=position,
            email=validated_data['email']
        )
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')
        
        if email and password:
            user = authenticate(request=self.context.get('request'), 
                              email=email, password=password)
            if not user:
                raise serializers.ValidationError('Invalid email or password')
        else:
            raise serializers.ValidationError('Must include email and password')
        
        data['user'] = user
        return data
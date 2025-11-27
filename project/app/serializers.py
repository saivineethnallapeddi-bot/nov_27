from rest_framework import serializers
from .models import Registration
from django.contrib.auth.hashers import make_password

class RegistrationSerializer(serializers.ModelSerializer):

    # Hash the password during serialization
    def validate_password(self, value):
        return make_password(value)

    class Meta:
        model = Registration
        fields = ['id', 'first_name', 'last_name', 'mobile_number', 'password']

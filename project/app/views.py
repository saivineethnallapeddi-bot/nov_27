from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegistrationSerializer
from .models import Registration
from django.contrib.auth.hashers import check_password

class RegisterUser(APIView):

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "User registered successfully!", "data": serializer.data},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginUser(APIView):

    def post(self, request):
        mobile = request.data.get("mobile_number")
        password = request.data.get("password")

        # Check if user exists
        try:
            user = Registration.objects.get(mobile_number=mobile)
        except Registration.DoesNotExist:
            return Response(
                {"error": "Mobile number not registered"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Check password
        if check_password(password, user.password):
            return Response(
                {
                    "message": "Login successful",
                    "user": {
                        "id": user.id,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                        "mobile_number": user.mobile_number,
                    }
                },
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {"error": "Invalid password"},
                status=status.HTTP_400_BAD_REQUEST
            )    


from django.shortcuts import render

def register_page(request):
    return render(request, "app/register.html")

def login_page(request):
    return render(request, "app/login.html")
from django.shortcuts import render

def dashboard_page(request):
    return render(request, "app/dashboard.html")


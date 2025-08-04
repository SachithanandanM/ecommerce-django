from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserSignInSerializer,UserSignUpSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model

from rest_framework.permissions import IsAuthenticated
from utils.authentication import CookieJWTAuthentication
from rest_framework.decorators import authentication_classes,permission_classes

User=get_user_model()

def home_page(request):
    return render(request,'accounts/home.html')

def signup_page(request):
    return render(request, 'accounts/signup.html')

def signin_page(request):
    return render(request, 'accounts/signin.html')

class UserSignUpView(APIView):
    def post(self,request):
        serializer=UserSignUpSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.save()
            return Response({'message':'User Registered Successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

class UserSignInView(APIView):
    def post(self,request):
        serializer=UserSignInSerializer(data=request.data)
        if serializer.is_valid():
            user=serializer.validated_data['user']
            refresh=RefreshToken.for_user(user)
            response=Response({'message': 'Login Success'}, status=status.HTTP_200_OK)

            response.set_cookie(
                key='access_token',
                value=str(refresh.access_token),
                httponly=True,
                secure=True,
                samesite='Lax',
                max_age=3600
            )

            response.set_cookie(
                key='refresh_token',
                value=str(refresh),
                httponly=True,
                secure=True,
                samesite='Lax',
                max_age=7*24*60*60
            )

            return response
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@authentication_classes([CookieJWTAuthentication])
@permission_classes([IsAuthenticated])
class UserInfoView(APIView):
    def get(self,request):
        user=request.user
        return Response({
            'fname':user.fname,
            'lname':user.lname,
            'email':user.email,
            'dob':user.dob,
        })
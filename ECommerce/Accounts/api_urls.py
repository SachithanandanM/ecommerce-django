from django.urls import path
from .views import UserSignInView, UserSignUpView, UserInfoView

urlpatterns = [
    path('signup/',UserSignUpView.as_view(), name='api-signup'),
    path('signin/',UserSignInView.as_view(), name='api-signin'),
    path('me/', UserInfoView.as_view(), name='api-me'),
]
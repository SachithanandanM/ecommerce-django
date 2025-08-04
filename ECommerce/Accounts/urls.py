from django.urls import path
from .views import home_page,signup_page,signin_page

urlpatterns = [
    path('',home_page,name='home'),
    path('signup/',signup_page,name='signup'),
    path('signin/',signin_page,name='signin'),
]
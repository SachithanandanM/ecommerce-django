from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
import bcrypt
from django.conf import settings
from Accounts.utils import check_password_with_pepper

class UserManager(BaseUserManager):
    def create_user(self,email,password=None,**extra_fields):
        if not email:
            raise ValueError("Users must provide an email")
        
        email=self.normalize_email(email)

        user=self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self,email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff',True)
        extra_fields.setdefault('is_superuser',True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        
        return self.create_user(email, password, **extra_fields)
    
class User(AbstractBaseUser, PermissionsMixin):
    fname=models.CharField('First Name',max_length=30)
    lname=models.CharField('Last Name',max_length=30)
    dob=models.DateField('Date of Birth')
    email=models.EmailField('E-Mail',unique=True)

    is_active=models.BooleanField(default=True)
    is_staff=models.BooleanField(default=False)

    USERNAME_FIELD='email'
    REQUIRED_FIELDS= ['fname','lname','dob']

    objects=UserManager()

    def set_password(self, raw_password):
        peppered=(raw_password+settings.PASSWORD_PEPPER).encode('utf-8')
        hashed=bcrypt.hashpw(peppered, bcrypt.gensalt()).decode('utf-8')
        self.password = hashed

    def check_password(self, raw_password):
        return check_password_with_pepper(raw_password,self.password)

    def __str__(self):
        return f"{self.fname} {self.lname}"
    
    def get_username(self):
        return f"{self.fname} {self.lname}"
import bcrypt
from django.conf import settings

def check_password_with_pepper(input_passwod,hashed_password):
    peppered_input=(input_passwod+settings.PASSWORD_PEPPER).encode('utf-8')
    return bcrypt.checkpw(peppered_input, hashed_password.encode('utf-8'))
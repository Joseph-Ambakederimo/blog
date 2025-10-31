from django import forms
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm



class SignUpForm(UserCreationForm):
    email = forms.EmailField()
    name = forms.CharField(max_length=100)
    

    class Meta:
        model = User
        fields = ( 'name', 'username',  'email', 'password1', 'password2')
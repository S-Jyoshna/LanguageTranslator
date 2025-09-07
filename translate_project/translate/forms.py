from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, required=True, label='Full Name')
    phone = forms.CharField(max_length=15, required=True, label='Phone Number')

    class Meta:
        model = User
        fields = ['username', 'first_name', 'phone', 'password1', 'password2']

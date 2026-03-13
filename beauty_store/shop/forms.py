

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Email Id',
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your email'
        })
    )
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter Password'
        })
    )


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter Password'
        })
    )

    class Meta:
        model = User
        fields = ['first_name', 'username', 'password']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'e.g Narmatha'
            }),
            'username': forms.EmailInput(attrs={
                'placeholder': 'Enter your email'
            }),
        }
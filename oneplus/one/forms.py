from django import forms
from .models import one 
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth.models import User

# Create your forms her 

class OneForm(forms.ModelForm):
    class Meta:
        model = one
        fields = ['text', 'photo']

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')       
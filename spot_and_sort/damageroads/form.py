from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Report

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['image', 'description', 'severity']
        widgets = {
            'image': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter detailed description of the damage'
            }),
            'severity': forms.Select(attrs={
                'class': 'form-control'
            })
        }
        labels = {
            'image': 'Upload Image',
            'description': 'Description',
            'severity': 'Severity Level'
        }


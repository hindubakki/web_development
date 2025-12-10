from django.db import models
from django.contrib.auth.models import User
from django.contrib import admin



# Create your models here.
class registration(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
class login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
class home(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()    
class reporting(models.Model):
    report_name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

from django.db import models

SEVERITY_CHOICES = [
    ("Low", "Low"),
    ("Medium", "Medium"),
    ("High", "High"),
    ("Critical", "Critical"),
]
class Report(models.Model):
    image = models.FileField(upload_to='uploads/', blank=True, null=True)
    description = models.TextField()
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)


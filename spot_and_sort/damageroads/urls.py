"""
URL configuration for spot_and_sort project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from damageroads import views
from .views import ReportCreateView
from .views import RegisterView, LoginView
from django.urls import path
from .views import safe_reports


urlpatterns = [
   path('index/', views.index, name='index'),
   path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('home/', views.home, name='home'),
    path('reporting/', views.reporting, name='reporting'),
    path('report/', ReportCreateView.as_view(), name='reporting'),
    path("safe-reports/", safe_reports, name="safe_reports"),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path(''
    ''
    '-report/', views.create_report, name='create_report'),
]

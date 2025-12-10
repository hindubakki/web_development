from urllib import request
from django.shortcuts import render, redirect

from rest_framework.parsers import MultiPartParser, FormParser # type: ignore
from rest_framework.response import Response # type: ignore
from rest_framework import status, generics # type: ignore
from .models import Report
from .serializer import ReportSerializer
from rest_framework import generics, status
from rest_framework.views import APIView
from django.contrib.auth import authenticate, login
from .serializer import UserSerializer # type: ignore
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.http import JsonResponse
from .models import Report   # make sure this matches your app structure
from django.contrib import messages
from .form import ReportForm


# Create your views here.
def index(request):
    return render(request, 'index.html')
def register(request):
     return render(request, 'registration.html', )
def login(request):
    return render(request, 'login.html')
def home(request):
    return render(request, 'home.html')
def reporting(request):
    return render(request, 'reporting.html')
class ReportCreateView(generics.ListCreateAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
# Registration View
class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()   # Creates the user
            login(request, user)       # Automatically logs them in
            return Response({"message": "Registration successful"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Login View
class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)  # Log the user in (Django session)
            return Response({"message": "Login successful"}, status=200)
        else:
            return Response({"error": "Invalid credentials"}, status=400)   


def safe_reports(request):
    reports = Report.objects.all().values("id", "image", "description", "severity", "created_at")
    return JsonResponse(list(reports), safe=False)

def create_report(request):
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Report submitted successfully!')
            return redirect('create_report')  # or redirect to another page
    else:
        form = ReportForm()
    return render(request, 'report_form.html', {'form': form})

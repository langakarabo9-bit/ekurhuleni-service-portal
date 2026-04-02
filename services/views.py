from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Issue

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'register.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def home(request):
    return render(request, 'home.html')

@login_required
def report_issue(request):
    if request.method == 'POST':
        Issue.objects.create(
            user=request.user,
            issue_type=request.POST['issue_type'],
            description=request.POST['description'],
            location=request.POST['location']
        )
        return redirect('track')
    return render(request, 'report.html')

@login_required
def track_issue(request):
    issues = Issue.objects.all()
    return render(request, 'track.html', {'issues': issues})


def about(request):
    return render(request, 'about.html')
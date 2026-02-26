from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

# Create your views here.
def register_view(request):
    form = UserCreationForm()
    return render(request, "users/register.html", {"form": form})

def user(request):
    return render(request, 'users/user.html')

def login(request):
    return render(request, 'users/login.html')
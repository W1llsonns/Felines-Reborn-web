from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from game.queries import insert_new_game_account, GameAccountExists
from game.hashing import game_password_hash
from django.db import transaction
from django.utils import timezone
from .models import GameAccountProvision


# Create your views here.
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                user = form.save()

                GameAccountProvision.objects.create(
                    username=form.cleaned_data["username"],
                    password_hash=game_password_hash(form.cleaned_data["password1"], algo="sha256"),
                    status=GameAccountProvision.Status.PENDING,
                )

                login(request, user)
                return redirect("users:login") 

    else:
        form = UserCreationForm()

    return render(request, "users/register.html", {"form": form})

@login_required(login_url="/users/login/")
def user_view(request):
    return render(request, 'users/user.html')

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            if 'next' in request.POST:
                return redirect(request.POST.get('next'))
            else:
                return redirect("users:user")
    else:
        form = AuthenticationForm()

    return render(request, 'users/login.html', {"form": form})

def logout_view(request):
    logout(request)
    return redirect("home")
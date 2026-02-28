from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from game.queries import insert_new_game_account, GameAccountExists
from django.db import transaction

# Create your views here.
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            raw_password = form.cleaned_data["password1"]

            try:
                insert_new_game_account(username, raw_password, algo="sha1")
            except GameAccountExists:
                form.add_error("username", "Login already exists.")
            except Exception:
                form.add_error(None, "Failed to create an account in the game database. Try Again.")
            else:
                with transaction.atomic():
                    user = form.save()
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
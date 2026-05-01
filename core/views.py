from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
# login function allows us to log in a user programmatically
# Note: This can be a bit confusing, but the login function does 
# not authenticate the user, it just logs them in.
# authenticate function allows us to authenticate a 
# user programmatically this tests the username and password against the database.

# Create your views here.

def register(request):
    # display blank form on GET, process on POST
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login after register
            return redirect("announcement_list")
        # invalid form will be re‑rendered below with errors
    else:
        form = UserRegistrationForm()

    return render(request, 'core/register.html', {'form': form})

# this is the optional piece.
def custom_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("announcement_list")
    else:
        form = AuthenticationForm()
    return render(request, "core/login.html", {"form": form})
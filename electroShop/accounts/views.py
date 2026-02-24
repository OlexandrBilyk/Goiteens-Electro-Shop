from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.http import HttpRequest
# from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.views.decorators.cache import cache_page

def register(request: HttpRequest):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            data = form.save()
            
            login(request, data)

            return redirect('profile')
        else:
            return redirect('register')
    else:
        form = CustomUserCreationForm()

        return render(request, 'auth/register.html', {'form': form})


@cache_page(60 * 5)
@login_required
def profile(request: HttpRequest):
    profile = Profile.objects.filter(user=request.user).first()

    return render(request, 'auth/profile.html', {'profile': profile})
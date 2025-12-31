from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('welcome')
        else:
            messages.error(request,"Invalid Username or Password!")

    return render(request,'login.html')


@login_required
def welcome(request):
    return render(request,'welcome.html', {"user": request.user})


def user_logout(request):
    logout(request)
    return redirect('login')

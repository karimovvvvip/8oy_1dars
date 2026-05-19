from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import RegisterForm, LoginForm
from django.contrib.auth.decorators import login_required

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Akkaunt muvaffaqiyatli ochildi!')
            return redirect('login')
        else:
            messages.error(request, 'Formada xatolik bor!')
    else:
        form = RegisterForm()

    return render(request, 'user/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            messages.success(request,f'Tizimga kirdingiz  {user.username}')
            return redirect('index')
    else:
        form = LoginForm()

    context = {
        'form':form
    }

    return render(request,'user/login.html',context)


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    return redirect('index')

from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages


def register(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Реєстрація успішна!")
            return redirect('index')
        else:
            messages.error(request, "Помилка при реєстрації")
    else:
        form = UserCreationForm()
    
    return render(
        request,
        template_name='auth_system/register.html',
        context={'form': form}
    )



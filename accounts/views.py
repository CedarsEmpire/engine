from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from .models import Profile

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, phone=form.cleaned_data.get('phone',''))
            login(request, user)
            return redirect('shareholder_dashboard')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import Profile
from .models import Investment, Dividend, Announcement

@login_required
def dashboard(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    investments = Investment.objects.filter(user=request.user).order_by('-date')[:10]
    dividends = Dividend.objects.filter(user=request.user).order_by('-date')[:10]
    announcements = Announcement.objects.all().order_by('-created_at')[:5]
    context = {
        'profile': profile,
        'investments': investments,
        'dividends': dividends,
        'announcements': announcements,
        'total_dividends': sum(d.amount for d in Dividend.objects.filter(user=request.user)),
    }
    return render(request, 'shareholder_dashboard/dashboard.html', context)

@login_required
def profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    return render(request, 'shareholder_dashboard/profile.html', {'profile': profile})

@login_required
def shareholder_contract_detail(request, reference):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    investment = get_object_or_404(Investment, user=request.user, reference=reference)
    context = {
        'profile': profile,
        'investment': investment,
    }
    return render(request, 'shareholder_dashboard/contract_detail.html', context)

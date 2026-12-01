from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.db.models import Sum
from .models import ShareholderProfile, ShareholderContract, ShareholderLedger

@login_required
def shareholder_dashboard(request):
    profile, _ = ShareholderProfile.objects.get_or_create(user=request.user)
    contracts = profile.contracts.all().order_by("-created_at")
    ledger = profile.ledger_entries.all()[:20]

    total_credits = profile.ledger_entries.filter(type="credit").aggregate(total=Sum("amount"))["total"] or 0
    total_debits = profile.ledger_entries.filter(type="debit").aggregate(total=Sum("amount"))["total"] or 0

    context = {
        "profile": profile,
        "contracts": contracts,
        "ledger": ledger,
        "total_credits": total_credits,
        "total_debits": total_debits,
        "active_contracts": contracts.filter(status="active").count(),
    }
    return render(request, "shareholder_dashboard/dashboard.html", context)

@login_required
def shareholder_contract_detail(request, reference):
    profile = get_object_or_404(ShareholderProfile, user=request.user)
    contract = get_object_or_404(ShareholderContract, shareholder=profile, reference=reference)
    return render(request, "shareholder_dashboard/contract_detail.html", {"contract": contract, "profile": profile})

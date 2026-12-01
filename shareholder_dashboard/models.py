from django.db import models
from django.db.models import Q
from django.conf import settings

User = settings.AUTH_USER_MODEL

class ShareholderProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="shareholder_profile")
    total_shares = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    share_value = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    total_invested = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    total_earned = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    is_active_shareholder = models.BooleanField(default=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(total_shares__gte=0), name="shareholder_shares_positive"),
            models.CheckConstraint(check=Q(total_invested__gte=0), name="shareholder_invested_positive"),
            models.CheckConstraint(check=Q(total_earned__gte=0), name="shareholder_earned_positive"),
        ]

    def __str__(self):
        return f"Shareholder: {self.user}"

class ShareholderContract(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("active", "Active"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]
    shareholder = models.ForeignKey(ShareholderProfile, on_delete=models.CASCADE, related_name="contracts")
    reference = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    expected_return = models.DecimalField(max_digits=18, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(amount__gt=0), name="contract_amount_positive"),
            models.CheckConstraint(check=Q(expected_return__gte=0), name="contract_return_positive"),
        ]

    def __str__(self):
        return f"{self.reference} - {self.title}"

class ShareholderLedger(models.Model):
    CREDIT = "credit"
    DEBIT = "debit"
    TYPE_CHOICES = [(CREDIT, "Credit"), (DEBIT, "Debit")]
    shareholder = models.ForeignKey(ShareholderProfile, on_delete=models.CASCADE, related_name="ledger_entries")
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    source = models.CharField(max_length=100)
    reference = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(check=Q(amount__gt=0), name="ledger_amount_positive"),
        ]
        ordering = ["-created_at"]

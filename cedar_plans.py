# cedar_plans.py
# CEDARS - Wealth & Health Membership Plans
# £100 - £100,000 | Each plan has ON / OFF so you can launch one at a time
# Deposit is synced to plan. Registration has max security checks.

# ============================================================
# 1. PLAN DEFINITION
# ============================================================

class CedarPlan:
    def __init__(self, code, name, category, min_amount, max_amount, benefits, enabled=False):
        self.code = code  # e.g. "wealth_sprout"
        self.name = name  # e.g. "Cedar Sprout"
        self.category = category  # "wealth" or "health"
        self.min_amount = min_amount
        self.max_amount = max_amount
        self.benefits = benefits
        self.enabled = enabled  # ON / OFF switch - launch control

    def is_eligible(self, amount: float):
        return self.min_amount <= amount <= self.max_amount

    def to_dict(self):
        return {
            "code": self.code,
            "name": self.name,
            "category": self.category,
            "range": f"£{self.min_amount:,} - £{self.max_amount:,}",
            "min": self.min_amount,
            "max": self.max_amount,
            "benefits": self.benefits,
            "enabled": self.enabled,
        }

# ============================================================
# 2. WEALTH PLANS - £100 to £100,000
# ============================================================

WEALTH_PLANS = [
    CedarPlan(
        code="wealth_sprout",
        name="Cedar Sprout",
        category="wealth",
        min_amount=100,
        max_amount=1000,
        benefits=[
            "Basic investment tracking",
            "Monthly wealth report",
            "Community access",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="wealth_growth",
        name="Cedar Growth",
        category="wealth",
        min_amount=1001,
        max_amount=10000,
        benefits=[
            "Advanced investment tracking",
            "Financial planning tools",
            "Priority customer support",
            "Quarterly growth review",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="wealth_prosperity",
        name="Cedar Prosperity",
        category="wealth",
        min_amount=10001,
        max_amount=50000,
        benefits=[
            "Personalized investment management",
            "Exclusive investment opportunities",
            "Dedicated financial advisor",
            "Wealth protection guidance",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="wealth_legacy",
        name="Cedar Legacy",
        category="wealth",
        min_amount=50001,
        max_amount=100000,
        benefits=[
            "High-end investment management",
            "Premium investment opportunities",
            "Personalized wealth planning",
            "Legacy & estate planning support",
            "Dedicated account manager",
        ],
        enabled=False,
    ),
]

# ============================================================
# 3. HEALTH PLANS - £100 to £100,000
# ============================================================

HEALTH_PLANS = [
    CedarPlan(
        code="health_vitality",
        name="Cedar Vitality",
        category="health",
        min_amount=100,
        max_amount=1000,
        benefits=[
            "Basic health tracking",
            "Monthly wellness tips",
            "Community access",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="health_balance",
        name="Cedar Balance",
        category="health",
        min_amount=1001,
        max_amount=10000,
        benefits=[
            "Advanced health tracking",
            "Wellness resources library",
            "Priority customer support",
            "Quarterly wellness review",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="health_harmony",
        name="Cedar Harmony",
        category="health",
        min_amount=10001,
        max_amount=50000,
        benefits=[
            "Personalized health coaching",
            "Exclusive wellness programs",
            "Dedicated health advisor",
            "Nutrition & fitness plan",
        ],
        enabled=False,
    ),
    CedarPlan(
        code="health_oasis",
        name="Cedar Oasis",
        category="health",
        min_amount=50001,
        max_amount=100000,
        benefits=[
            "High-end health management",
            "Premium wellness programs",
            "Personalized health planning",
            "Annual full health retreat access",
            "Dedicated health manager",
        ],
        enabled=False,
    ),
]

ALL_PLANS = WEALTH_PLANS + HEALTH_PLANS

# ============================================================
# 4. ON / OFF CONTROL - LAUNCH ONE AT A TIME
# ============================================================

def enable_plan(code: str):
    """Turn ONE plan ON. All others stay as they are."""
    for p in ALL_PLANS:
        if p.code == code:
            p.enabled = True
            return {"ok": True, "message": f"{p.name} is now LIVE"}
    return {"ok": False, "message": "Plan code not found"}

def disable_plan(code: str):
    for p in ALL_PLANS:
        if p.code == code:
            p.enabled = False
            return {"ok": True, "message": f"{p.name} is now OFF"}
    return {"ok": False, "message": "Plan code not found"}

def launch_only(code: str):
    """Launch ONLY this one plan, turn all others OFF. Use this for staged launch."""
    found = False
    for p in ALL_PLANS:
        if p.code == code:
            p.enabled = True
            found = True
        else:
            p.enabled = False
    if not found:
        return {"ok": False, "message": "Plan code not found"}
    return {"ok": True, "message": f"Only {code} is LIVE. All others OFF."}

def get_live_plans():
    return [p.to_dict() for p in ALL_PLANS if p.enabled]

def get_all_plans():
    return [p.to_dict() for p in ALL_PLANS]

# ============================================================
# 5. FIND PLAN FROM DEPOSIT AMOUNT + CATEGORY
# ============================================================

def get_plan_for_amount(amount: float, category: str):
    """Returns plan if amount fits AND plan is enabled. Else error."""
    category = category.lower().strip()
    if category not in ["wealth", "health"]:
        return {"ok": False, "reason": "Category must be 'wealth' or 'health'"}

    if amount < 100 or amount > 100000:
        return {"ok": False, "reason": "Amount must be between £100 and £100,000"}

    plans = WEALTH_PLANS if category == "wealth" else HEALTH_PLANS

    for plan in plans:
        if plan.is_eligible(amount):
            if not plan.enabled:
                return {"ok": False, "reason": f"{plan.name} is not yet launched. It is OFF."}
            return {"ok": True, "plan": plan.to_dict()}

    return {"ok": False, "reason": "No matching plan for this amount"}

# ============================================================
# 6. MAX SECURITY REGISTRATION
# ============================================================

import re

def check_password_strength(password: str):
    """Max security: 10+ chars, upper, lower, number, special."""
    if len(password) < 10:
        return {"ok": False, "reason": "Password must be at least 10 characters"}
    if not re.search(r"[A-Z]", password):
        return {"ok": False, "reason": "Password needs 1 uppercase letter"}
    if not re.search(r"[a-z]", password):
        return {"ok": False, "reason": "Password needs 1 lowercase letter"}
    if not re.search(r"[0-9]", password):
        return {"ok": False, "reason": "Password needs 1 number"}
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>\/?]", password):
        return {"ok": False, "reason": "Password needs 1 special character"}
    return {"ok": True, "reason": "Strong password"}

def verify_registration_secure(email: str, password: str, existing_emails: list):
    # 1. Email format
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email or ""):
        return {"ok": False, "reason": "Invalid email format"}
    # 2. Duplicate check - case insensitive
    if email.lower() in [e.lower() for e in existing_emails]:
        return {"ok": False, "reason": "Duplicate account - email already registered"}
    # 3. Password strength
    pw = check_password_strength(password)
    if not pw["ok"]:
        return pw
    # 4. Passed - next step in real app: send email verification code + require 2FA setup
    return {
        "ok": True,
        "reason": "Verified - send email verification code and setup 2FA",
        "next_step": "email_verification + 2FA",
    }

# ============================================================
# 7. DEPOSIT SYNCED TO PLAN
# ============================================================

def sync_deposit_to_plan(user_id: str, amount: float, category: str, proof_provided: bool):
    """
    Deposit -> checks proof -> finds plan -> returns plan assigned.
    Use this inside deposit_worker.py
    """
    if amount <= 0:
        return {"ok": False, "reason": "Invalid amount"}
    if not proof_provided:
        return {"ok": False, "reason": "No proof provided - deposit rejected"}
    if amount > 10000:
        return {"ok": False, "reason": "High value - needs human review", "needs_review": True}

    result = get_plan_for_amount(amount, category)
    if not result["ok"]:
        return result

    return {
        "ok": True,
        "user_id": user_id,
        "amount": amount,
        "category": category,
        "plan_assigned": result["plan"],
        "message": f"Deposit synced - assigned to {result['plan']['name']}",
    }

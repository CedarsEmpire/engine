from django.urls import path
from . import views

app_name = "shareholder_dashboard"

urlpatterns = [
    path("", views.shareholder_dashboard, name="dashboard"),
    path("contract/<str:reference>/", views.shareholder_contract_detail, name="contract_detail"),
]

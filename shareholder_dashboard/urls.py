from django.urls import path
from . import views

app_name = "shareholder_dashboard"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("profile/", views.profile, name="profile"),
]

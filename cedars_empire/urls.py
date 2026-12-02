from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

def home(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('/admin-control/dashboard/')
        return redirect('/shareholder/dashboard/')
    return redirect('/accounts/login/')

urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('shareholder/', include('shareholder_dashboard.urls')),
    path('admin-control/', include('admin_control_center.urls')),
    path('accounts/', include('accounts.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

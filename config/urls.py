from django.contrib import admin
from django.urls import path, include
from apps.accounts.views import login_view
from apps.dashboard.views import dashboard_view
from django.contrib.auth import views as auth_views
from django.conf.urls.i18n import i18n_patterns
from apps.reports.api_views import ReportAPIView, DashboardAPIView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('i18n/', include('django.conf.urls.i18n')),
    path('accounts/', include('apps.accounts.urls')),
]

urlpatterns += i18n_patterns(
    path('', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('transactions/', include('apps.transactions.urls')),
    path('wallets/', include('apps.wallets.urls')),
    path('categories/', include('apps.categories.urls')),

    path('api/', include('apps.wallets.api_urls')),
    path('api/', include('apps.categories.urls')),
    path('api/', include('apps.currency.api_urls')),
    path('api/', include('apps.transactions.api_urls')),
    path('api/', include('apps.dashboard.api_urls')),
    path('api/', include('apps.reports.api_urls')),
)

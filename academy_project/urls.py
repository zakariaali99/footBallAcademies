from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls')),
    path('', include('apps.dashboard.urls')),
    path('players/', include('apps.players.urls')),
    path('groups/', include('apps.groups.urls')),
    path('attendance/', include('apps.attendance.urls')),
    path('training/', include('apps.training.urls')),
    path('matches/', include('apps.matches.urls')),
    path('finance/', include('apps.finance.urls')),
    path('shop/', include('apps.shop.urls')),
    path('reports/', include('apps.reports.urls')),
    path('settings/', include('apps.settings_app.urls')),
    path('users/', include('apps.users.urls')),
    path('coaches/', include('apps.coaches.urls')),
    path('api/', include('academy_project.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

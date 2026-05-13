from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.players.api_views import PlayerViewSet
from apps.dashboard.api_views import DashboardStatsView

router = DefaultRouter()
router.register(r'players', PlayerViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/stats/', DashboardStatsView.as_view(), name='dashboard-stats'),
]

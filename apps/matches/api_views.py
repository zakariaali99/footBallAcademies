from rest_framework import viewsets, permissions
from .models import Match, MatchPlayerStat
from .serializers import MatchSerializer, MatchPlayerStatSerializer


class MatchViewSet(viewsets.ModelViewSet):
    queryset = Match.objects.all()
    serializer_class = MatchSerializer
    permission_classes = [permissions.IsAuthenticated]


class MatchPlayerStatViewSet(viewsets.ModelViewSet):
    queryset = MatchPlayerStat.objects.all()
    serializer_class = MatchPlayerStatSerializer
    permission_classes = [permissions.IsAuthenticated]

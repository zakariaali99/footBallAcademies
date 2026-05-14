from rest_framework import serializers
from .models import Match, MatchPlayerStat


class MatchPlayerStatSerializer(serializers.ModelSerializer):
    player_name = serializers.CharField(source='player.full_name', read_only=True)

    class Meta:
        model = MatchPlayerStat
        fields = '__all__'


class MatchSerializer(serializers.ModelSerializer):
    player_stats = MatchPlayerStatSerializer(many=True, read_only=True)

    class Meta:
        model = Match
        fields = '__all__'

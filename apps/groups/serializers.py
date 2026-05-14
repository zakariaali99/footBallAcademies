from rest_framework import serializers
from .models import Group


class GroupSerializer(serializers.ModelSerializer):
    player_count = serializers.ReadOnlyField()

    class Meta:
        model = Group
        fields = '__all__'

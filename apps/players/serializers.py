from rest_framework import serializers
from .models import Player

class PlayerSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    subscription_status = serializers.ReadOnlyField()
    attendance_rate = serializers.ReadOnlyField()
    group_name = serializers.CharField(source='group.name', read_only=True)

    class Meta:
        model = Player
        fields = [
            'id', 'full_name', 'birth_date', 'phone', 'parent_phone',
            'address', 'group', 'group_name', 'photo', 'status',
            'notes', 'join_date', 'age', 'subscription_status',
            'attendance_rate'
        ]

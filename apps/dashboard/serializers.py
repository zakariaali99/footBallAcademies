from rest_framework import serializers
from apps.players.models import Player
from apps.groups.models import Group
from apps.attendance.models import Attendance
from apps.finance.models import Payment, Expense
from datetime import date

class DashboardStatsSerializer(serializers.Serializer):
    players_count = serializers.IntegerField()
    groups_count = serializers.IntegerField()
    today_attendance = serializers.IntegerField()
    monthly_revenue = serializers.FloatField()
    chart_labels = serializers.ListField(child=serializers.CharField())
    revenue_data = serializers.ListField(child=serializers.FloatField())
    expense_data = serializers.ListField(child=serializers.FloatField())

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Sum
from datetime import date, timedelta
from apps.players.models import Player
from apps.groups.models import Group
from apps.attendance.models import Attendance
from apps.finance.models import Payment, Expense
from .serializers import DashboardStatsSerializer

class DashboardStatsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = date.today()
        
        stats = {
            'players_count': Player.objects.filter(status='active').count(),
            'groups_count': Group.objects.filter(is_active=True).count(),
            'today_attendance': Attendance.objects.filter(date=today, status='present').count(),
            'monthly_revenue': Payment.objects.filter(
                date__year=today.year,
                date__month=today.month,
            ).aggregate(total=Sum('amount'))['total'] or 0,
        }

        chart_labels = []
        revenue_data = []
        expense_data = []

        for i in range(5, -1, -1):
            # Simple month calculation
            month_date = today - timedelta(days=i * 30)
            chart_labels.append(month_date.strftime('%b'))

            revenue = Payment.objects.filter(
                date__year=month_date.year,
                date__month=month_date.month,
            ).aggregate(total=Sum('amount'))['total'] or 0
            expense = Expense.objects.filter(
                date__year=month_date.year,
                date__month=month_date.month,
            ).aggregate(total=Sum('amount'))['total'] or 0

            revenue_data.append(float(revenue))
            expense_data.append(float(expense))

        data = {
            **stats,
            'chart_labels': chart_labels,
            'revenue_data': revenue_data,
            'expense_data': expense_data,
        }
        
        return Response(data)

from datetime import date, timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.db.models import Sum, Count
from apps.players.models import Player
from apps.groups.models import Group
from apps.attendance.models import Attendance
from apps.finance.models import Payment, Expense
from apps.matches.models import Match


class FinancialReportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = date.today()
        year = int(request.query_params.get('year', today.year))

        monthly_data = []
        for m in range(1, 13):
            revenue = Payment.objects.filter(
                date__year=year, date__month=m
            ).aggregate(total=Sum('amount'))['total'] or 0
            expenses = Expense.objects.filter(
                date__year=year, date__month=m
            ).aggregate(total=Sum('amount'))['total'] or 0
            monthly_data.append({
                'month': m,
                'revenue': float(revenue),
                'expenses': float(expenses),
                'net': float(revenue) - float(expenses),
            })

        return Response({
            'year': year,
            'total_revenue': sum(d['revenue'] for d in monthly_data),
            'total_expenses': sum(d['expenses'] for d in monthly_data),
            'net_profit': sum(d['net'] for d in monthly_data),
            'monthly': monthly_data,
        })


class AttendanceReportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = date.today()
        start_date = today - timedelta(days=30)

        group = request.query_params.get('group')
        qs = Attendance.objects.filter(date__gte=start_date)
        if group:
            qs = qs.filter(group_id=group)

        total = qs.count()
        present = qs.filter(status='present').count()
        absent = qs.filter(status='absent').count()
        late = qs.filter(status='late').count()
        excused = qs.filter(status='excused').count()

        return Response({
            'period': {'start': start_date, 'end': today},
            'total_records': total,
            'present': present,
            'absent': absent,
            'late': late,
            'excused': excused,
            'attendance_rate': round((present / total * 100), 1) if total else 0,
        })


class PlayerReportView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        total_players = Player.objects.count()
        active = Player.objects.filter(status='active').count()
        inactive = Player.objects.filter(status='inactive').count()

        group_counts = (
            Player.objects.filter(status='active')
            .values('group__name')
            .annotate(count=Count('id'))
            .order_by('-count')
        )

        return Response({
            'total_players': total_players,
            'active': active,
            'inactive': inactive,
            'by_group': list(group_counts),
        })

from datetime import date

from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import render

from apps.attendance.models import Attendance
from apps.finance.models import Expense, Payment
from apps.groups.models import Group
from apps.players.models import Player


@login_required
def index(request):
    """لوحة التحكم الرئيسية"""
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

    alerts = Player.objects.filter(status='active')[:5]
    recent_attendance = Attendance.objects.select_related('player', 'group').order_by('-created_at')[:5]

    chart_labels = []
    revenue_data = []
    expense_data = []

    import datetime

    for i in range(5, -1, -1):
        month_date = today - datetime.timedelta(days=i * 30)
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

    context = {
        'stats': stats,
        'alerts': alerts,
        'recent_attendance': recent_attendance,
        'chart_labels': chart_labels,
        'revenue_data': revenue_data,
        'expense_data': expense_data,
    }

    return render(request, 'dashboard/index.html', context)


@login_required
def search(request):
    """البحث العام في النظام"""
    query = request.GET.get('q', '')
    players = []
    groups = []

    if query:
        players = Player.objects.filter(
            Q(full_name__icontains=query) | Q(phone__icontains=query)
        ).distinct()
        groups = Group.objects.filter(name__icontains=query)

    return render(request, 'dashboard/search_results.html', {
        'query': query,
        'players': players,
        'groups': groups,
    })

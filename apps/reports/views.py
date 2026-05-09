from datetime import date
from django.contrib.auth.decorators import login_required
from academy_project.decorators import admin_only
from django.db.models import Count, Q, Sum
from django.shortcuts import render
from apps.attendance.models import Attendance
from apps.finance.models import Expense, Payment
from apps.groups.models import Group
from apps.players.models import Player
from apps.settings_app.models import AcademySettings


@login_required
@admin_only
def analytics_view(request):
    """التقارير والإحصائيات"""
    today = date.today()
    academy = AcademySettings.get_settings()
    active_players = Player.objects.filter(status='active').count()
    groups_data = list(
        Group.objects.annotate(
            count=Count('players', filter=Q(players__status='active'))
        ).values('name', 'count')
    )

    def shift_month(year, month, delta):
        month += delta
        year += (month - 1) // 12
        month = ((month - 1) % 12) + 1
        return year, month

    start_year, start_month = shift_month(today.year, today.month, -5)
    months = []
    revenue_data = []
    expense_data = []

    for index in range(6):
        year, month = shift_month(start_year, start_month, index)
        months.append(f"{month:02d}/{year}")
        revenue = Payment.objects.filter(date__year=year, date__month=month).aggregate(total=Sum('amount'))['total'] or 0
        expense = Expense.objects.filter(date__year=year, date__month=month).aggregate(total=Sum('amount'))['total'] or 0
        revenue_data.append(float(revenue))
        expense_data.append(float(expense))

    group_attendance = []
    for group in Group.objects.filter(is_active=True):
        present_count = Attendance.objects.filter(group=group, status='present').count()
        group_attendance.append((group.name, present_count))

    top_attendance_group = max(group_attendance, key=lambda item: item[1], default=('لا توجد بيانات', 0))[0]
    current_month_revenue = revenue_data[-1] if revenue_data else 0
    previous_month_revenue = revenue_data[-2] if len(revenue_data) > 1 else 0
    expected_revenue = float(academy.monthly_fee) * active_players
    collection_rate = round((current_month_revenue / expected_revenue) * 100, 1) if expected_revenue else 0
    new_players_count = Player.objects.filter(join_date__year=today.year, join_date__month=today.month).count()

    if previous_month_revenue:
        revenue_growth = round(((current_month_revenue - previous_month_revenue) / previous_month_revenue) * 100, 1)
    elif current_month_revenue:
        revenue_growth = 100.0
    else:
        revenue_growth = 0

    context = {
        'groups_data': groups_data,
        'chart_labels': months,
        'revenue_data': revenue_data,
        'expense_data': expense_data,
        'top_attendance_group': top_attendance_group,
        'collection_rate': collection_rate,
        'new_players_count': new_players_count,
        'revenue_growth': revenue_growth,
    }
    return render(request, 'reports/analytics.html', context)

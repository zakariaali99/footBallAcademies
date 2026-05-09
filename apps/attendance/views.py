from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from academy_project.decorators import coach_required
from apps.groups.models import Group
from apps.players.models import Player
from .models import Attendance


@login_required
@coach_required
def daily_attendance(request):
    """تسجيل الحضور اليومي"""
    today = date.today()
    selected_group = None
    players = []

    group_id = request.GET.get('group')
    if group_id:
        selected_group = get_object_or_404(Group, pk=group_id)
        players = Player.objects.filter(group=selected_group, status='active').select_related('group')

    if request.method == 'POST':
        group_id = request.POST.get('group_id')
        selected_group = get_object_or_404(Group, pk=group_id)
        players = Player.objects.filter(group=selected_group, status='active')
        attendance_data = request.POST.getlist('attendance')
        all_players = request.POST.getlist('all_players')

        for player_id in all_players:
            status = 'present' if player_id in attendance_data else 'absent'
            Attendance.objects.update_or_create(
                player_id=player_id,
                date=today,
                training=None,
                defaults={
                    'status': status,
                    'group': selected_group,
                    'notes': request.POST.get(f'notes_{player_id}', '').strip(),
                    'recorded_by': request.user,
                },
            )

        messages.success(request, f'تم حفظ حضور مجموعة {selected_group.name} بنجاح')
        return redirect(f"{reverse('attendance:daily')}?group={selected_group.pk}")

    groups = Group.objects.all()
    return render(request, 'attendance/daily.html', {
        'groups': groups,
        'selected_group': selected_group,
        'players': players,
        'today': today,
    })


@login_required
@coach_required
def attendance_history(request):
    """سجل الحضور"""
    history = Attendance.objects.select_related('player', 'group').order_by('-date', '-created_at')
    return render(request, 'attendance/history.html', {'history': history})

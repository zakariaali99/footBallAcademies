from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from academy_project.decorators import coach_required
from apps.groups.models import Group
from apps.players.models import Player
from .models import Match, MatchPlayerStat
from .forms import MatchForm


def _resolve_result(status, our_score, opponent_score):
    if status != 'finished':
        return 'pending'
    if our_score > opponent_score:
        return 'win'
    if our_score < opponent_score:
        return 'loss'
    return 'draw'


@login_required
def match_list(request):
    matches = Match.objects.select_related('group').order_by('-date')
    return render(request, 'matches/list.html', {'matches': matches})


@login_required
@coach_required
def match_create(request):
    if request.method == 'POST':
        form = MatchForm(request.POST)
        if form.is_valid():
            match = form.save(commit=False)
            match.result = _resolve_result(match.status, match.our_score, match.opponent_score)
            match.save()
            messages.success(request, f'تم إضافة المباراة ضد {match.opponent} بنجاح')
            return redirect('matches:detail', pk=match.pk)
    else:
        form = MatchForm(initial={'date': date.today(), 'status': 'upcoming'})

    return render(request, 'matches/create.html', {'form': form})


@login_required
@coach_required
def match_detail(request, pk):
    match = get_object_or_404(Match, pk=pk)
    stats = MatchPlayerStat.objects.filter(match=match).select_related('player').order_by(
        '-goals',
        '-assists',
        'player__full_name',
    )

    if request.method == 'POST':
        player_id = request.POST.get('player')
        goals = int(request.POST.get('goals') or 0)
        assists = int(request.POST.get('assists') or 0)
        played = request.POST.get('played') == 'on'

        MatchPlayerStat.objects.update_or_create(
            match=match,
            player_id=player_id,
            defaults={
                'goals': goals,
                'assists': assists,
                'played': played,
            },
        )
        messages.success(request, 'تم تحديث إحصائيات اللاعب')
        return redirect('matches:detail', pk=pk)

    stat_player_ids = stats.values_list('player_id', flat=True)
    available_players = Player.objects.filter(group=match.group, status='active').exclude(id__in=stat_player_ids)

    return render(request, 'matches/detail.html', {
        'match': match,
        'stats': stats,
        'available_players': available_players,
    })

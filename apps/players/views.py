from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from academy_project.decorators import coach_required
from .models import Player
from .forms import PlayerForm
from django.contrib import messages

@login_required
def player_list(request):
    players = Player.objects.select_related('group').all()
    return render(request, 'players/list.html', {'players': players})

@login_required
@coach_required
def player_create(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST, request.FILES)
        if form.is_valid():
            player = form.save()
            messages.success(request, f'تم إضافة اللاعب {player.full_name} بنجاح')
            return redirect('players:list')
    else:
        form = PlayerForm()
    return render(request, 'players/create.html', {'form': form})

@login_required
def player_profile(request, pk):
    player = get_object_or_404(Player, pk=pk)
    return render(request, 'players/profile.html', {'player': player})

@login_required
@coach_required
def player_edit(request, pk):
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        form = PlayerForm(request.POST, request.FILES, instance=player)
        if form.is_valid():
            form.save()
            messages.success(request, f'تم تحديث بيانات {player.full_name}')
            return redirect('players:profile', pk=pk)
    else:
        form = PlayerForm(instance=player)
    return render(request, 'players/edit.html', {'form': form, 'player': player})

from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from academy_project.decorators import admin_only
from .models import Group
from .forms import GroupForm


User = get_user_model()


@login_required
def group_list(request):
    groups = Group.objects.all()
    return render(request, 'groups/list.html', {'groups': groups})


@login_required
@admin_only
def group_create(request):
    if request.method == 'POST':
        form = GroupForm(request.POST)
        if form.is_valid():
            group = form.save()
            messages.success(request, f'تم إنشاء المجموعة {group.name}')
            return redirect('groups:list')
    else:
        form = GroupForm()

    return render(request, 'groups/create.html', {'form': form})


@login_required
def group_detail(request, pk):
    group = get_object_or_404(Group, pk=pk)
    players = group.players.all()
    return render(request, 'groups/detail.html', {'group': group, 'players': players})

from datetime import date
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from academy_project.decorators import coach_required
from apps.groups.models import Group
from .models import Training
from .forms import TrainingForm


User = get_user_model()


@login_required
def schedule_list(request):
    """عرض جدول التدريبات"""
    upcoming_trainings = Training.objects.select_related('group', 'coach').filter(
        date__gte=date.today()
    ).order_by('date', 'start_time')
    past_trainings = Training.objects.select_related('group', 'coach').filter(
        date__lt=date.today()
    ).order_by('-date', '-start_time')[:10]

    return render(request, 'training/schedule.html', {
        'upcoming': upcoming_trainings,
        'past': past_trainings,
    })


@login_required
@coach_required
def add_training(request):
    """إضافة وحدة تدريبية"""
    if request.method == 'POST':
        form = TrainingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تمت إضافة الوحدة التدريبية للجدول بنجاح')
            return redirect('training:schedule')
    else:
        form = TrainingForm(initial={'date': date.today()})

    return render(request, 'training/add.html', {'form': form})

from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import HttpResponseNotAllowed
from .models import Notification

@login_required
def notification_list(request):
    notifications = Notification.objects.filter(user=request.user)
    paginator = Paginator(notifications, 20)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    return render(request, 'notifications/list.html', {
        'notifications': page_obj.object_list,
        'page_obj': page_obj,
    })

@login_required
def mark_as_read(request, pk):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.read = True
    notification.save()
    return redirect('notifications:list')

@login_required
def mark_all_read(request):
    if request.method != 'POST':
        return HttpResponseNotAllowed(['POST'])
    Notification.objects.filter(user=request.user, read=False).update(read=True)
    messages.success(request, 'تم تحديد جميع الإشعارات كمقروءة')
    return redirect('notifications:list')

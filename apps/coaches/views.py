from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from academy_project.decorators import admin_only
from django.contrib.auth import get_user_model
from django.contrib import messages
from apps.groups.models import Group

User = get_user_model()


@login_required
@admin_only
def coach_list(request):
    """قائمة المدربين"""
    coaches = User.objects.filter(role='coach').select_related('coached_groups').order_by('first_name')
    return render(request, 'coaches/list.html', {'coaches': coaches})


@login_required
@admin_only
def coach_create(request):
    """إضافة مدرب جديد"""
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        phone = request.POST.get('phone', '')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'اسم المستخدم موجود بالفعل')
            return render(request, 'coaches/create.html')
        
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role='coach',
            phone=phone
        )
        messages.success(request, f'تم إضافة المدرب {user.get_full_name()} بنجاح')
        return redirect('coaches:list')
    
    return render(request, 'coaches/create.html')


@login_required
@admin_only
def coach_edit(request, pk):
    """تعديل مدرب"""
    coach = get_object_or_404(User, pk=pk, role='coach')
    
    if request.method == 'POST':
        coach.first_name = request.POST.get('first_name')
        coach.last_name = request.POST.get('last_name')
        coach.phone = request.POST.get('phone', '')
        
        password = request.POST.get('password')
        if password:
            coach.set_password(password)
        
        coach.save()
        messages.success(request, f'تم تحديث بيانات {coach.get_full_name()}')
        return redirect('coaches:list')
    
    return render(request, 'coaches/edit.html', {'coach': coach})


@login_required
@admin_only
def coach_delete(request, pk):
    """حذف مدرب"""
    coach = get_object_or_404(User, pk=pk, role='coach')
    
    if request.method == 'POST':
        coach.delete()
        messages.success(request, f'تم حذف المدرب {coach.get_full_name()}')
        return redirect('coaches:list')
    
    return render(request, 'coaches/delete.html', {'coach': coach})
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from academy_project.decorators import admin_only
from django.contrib.auth import get_user_model
from django.contrib import messages

User = get_user_model()


@login_required
@admin_only
def user_list(request):
    """قائمة المستخدمين"""
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'users/list.html', {'users': users})


@login_required
@admin_only
def user_create(request):
    """إضافة مستخدم جديد"""
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        role = request.POST.get('role')
        password = request.POST.get('password')
        phone = request.POST.get('phone', '')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'اسم المستخدم موجود بالفعل')
            return render(request, 'users/create.html')
        
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role=role,
            phone=phone
        )
        messages.success(request, f'تم إضافة المستخدم {user.get_full_name()} بنجاح')
        return redirect('users:list')
    
    return render(request, 'users/create.html')


@login_required
@admin_only
def user_edit(request, pk):
    """تعديل مستخدم"""
    user = get_object_or_404(User, pk=pk)
    
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.role = request.POST.get('role')
        user.phone = request.POST.get('phone', '')
        
        password = request.POST.get('password')
        if password:
            user.set_password(password)
        
        user.save()
        messages.success(request, f'تم تحديث بيانات {user.get_full_name()}')
        return redirect('users:list')
    
    return render(request, 'users/edit.html', {'user': user})


@login_required
@admin_only
def user_delete(request, pk):
    """حذف مستخدم"""
    user = get_object_or_404(User, pk=pk)
    
    if user == request.user:
        messages.error(request, 'لا يمكنك حذف حسابك الخاص')
        return redirect('users:list')
    
    if request.method == 'POST':
        user.delete()
        messages.success(request, f'تم حذف المستخدم {user.get_full_name()}')
        return redirect('users:list')
    
    return render(request, 'users/delete.html', {'user': user})
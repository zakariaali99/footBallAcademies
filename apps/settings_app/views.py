from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from academy_project.decorators import admin_only
from .models import AcademySettings
from .forms import AcademySettingsForm
from django.contrib import messages
from django.conf import settings
import os
import shutil
from datetime import datetime

@login_required
@admin_only
def settings_view(request):
    """إعدادات النظام"""
    academy = AcademySettings.get_settings()
    
    if request.method == 'POST':
        form = AcademySettingsForm(request.POST, request.FILES, instance=academy)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث الإعدادات بنجاح')
            return redirect('settings_app:settings')
    else:
        form = AcademySettingsForm(instance=academy)
        
    # عرض قائمة النسخ الاحتياطية
    backup_dir = os.path.join(settings.BASE_DIR, 'backups')
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    backups = sorted(os.listdir(backup_dir), reverse=True)
    
    return render(request, 'settings_app/settings.html', {
        'form': form,
        'academy': academy,
        'backups': backups
    })

@login_required
@admin_only
def backup_database(request):
    """إنشاء نسخة احتياطية يدوية"""
    db_path = settings.DATABASES['default']['NAME']
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_name = f'academy_backup_{timestamp}.sqlite3'
    backup_dir = os.path.join(settings.BASE_DIR, 'backups')
    
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
        
    backup_path = os.path.join(backup_dir, backup_name)
    shutil.copy2(db_path, backup_path)
    
    messages.success(request, f'تم إنشاء النسخة الاحتياطية بنجاح: {backup_name}')
    return redirect('settings_app:settings')

@login_required
@admin_only
def download_backup(request, filename):
    """تحميل ملف نسخة احتياطية"""
    from django.http import FileResponse, Http404
    backup_dir = os.path.join(settings.BASE_DIR, 'backups')
    file_path = os.path.join(backup_dir, filename)
    
    # Security check: ensure path is within backup_dir
    if not os.path.abspath(file_path).startswith(os.path.abspath(backup_dir)):
        raise Http404
        
    if os.path.exists(file_path):
        return FileResponse(open(file_path, 'rb'), as_attachment=True)
    raise Http404

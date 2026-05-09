from .models import AcademySettings

def academy_info(request):
    """إرجاع إعدادات الأكاديمية لجميع القوالب"""
    return {
        'academy': AcademySettings.get_settings()
    }

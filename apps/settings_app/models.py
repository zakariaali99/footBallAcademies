from django.db import models

class AcademySettings(models.Model):
    """إعدادات الأكاديمية — سجل واحد فقط"""
    name = models.CharField(max_length=200, default='أكاديمية النخبة', verbose_name='اسم الأكاديمية')
    logo = models.ImageField(upload_to='logos/', blank=True, verbose_name='الشعار')
    phone = models.CharField(max_length=20, blank=True, verbose_name='رقم الهاتف')
    email = models.EmailField(blank=True, verbose_name='البريد الإلكتروني')
    monthly_fee = models.DecimalField(max_digits=10, decimal_places=2, default=100.00,
                                      verbose_name='قيمة الاشتراك الشهري')
    currency_symbol = models.CharField(max_length=10, default='د.ل', verbose_name='رمز العملة')
    address = models.TextField(blank=True, verbose_name='العنوان')

    class Meta:
        verbose_name = 'إعدادات'
        verbose_name_plural = 'إعدادات الأكاديمية'

    def save(self, *args, **kwargs):
        """ضمان وجود سجل واحد فقط"""
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_settings(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return self.name

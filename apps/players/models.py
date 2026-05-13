from django.db import models
from datetime import date

class Player(models.Model):
    """نموذج اللاعب"""
    STATUS_CHOICES = [
        ('active', 'نشط'),
        ('inactive', 'غير نشط'),
        ('suspended', 'موقوف'),
    ]

    full_name = models.CharField(max_length=200, verbose_name='الاسم الرباعي')
    birth_date = models.DateField(verbose_name='تاريخ الميلاد')
    phone = models.CharField(max_length=20, blank=True, verbose_name='رقم الهاتف')
    parent_phone = models.CharField(max_length=20, verbose_name='رقم ولي الأمر')
    address = models.TextField(blank=True, verbose_name='العنوان')
    group = models.ForeignKey('groups.Group', on_delete=models.SET_NULL,
                              null=True, blank=True, related_name='players',
                              verbose_name='المجموعة')
    photo = models.ImageField(upload_to='players/', blank=True, verbose_name='صورة اللاعب')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active',
                              verbose_name='الحالة')
    notes = models.TextField(blank=True, verbose_name='ملاحظات فنية')
    join_date = models.DateField(auto_now_add=True, verbose_name='تاريخ الانضمام')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'لاعب'
        verbose_name_plural = 'اللاعبون'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'join_date']),
            models.Index(fields=['group', 'status']),
            models.Index(fields=['full_name']),
            models.Index(fields=['birth_date']),
        ]

    def __str__(self):
        return self.full_name

    @property
    def age(self):
        """حساب العمر"""
        today = date.today()
        return today.year - self.birth_date.year - (
            (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )

    def clean(self):
        from datetime import date as date_module
        super().clean()
        if self.birth_date:
            age = (date_module.today() - self.birth_date).days // 365
            if age < 5 or age > 50:
                from django.core.exceptions import ValidationError
                raise ValidationError({'birth_date': 'العمر يجب أن يكون بين 5 و 50 سنة'})
        if self.phone:
            import re
            phone_clean = re.sub(r'[\s\-\(\)]', '', self.phone)
            if not re.match(r'^\+?[0-9]{8,15}$', phone_clean):
                from django.core.exceptions import ValidationError
                raise ValidationError({'phone': 'رقم الهاتف غير صالح'})
        if self.parent_phone:
            import re
            parent_phone_clean = re.sub(r'[\s\-\(\)]', '', self.parent_phone)
            if not re.match(r'^\+?[0-9]{8,15}$', parent_phone_clean):
                from django.core.exceptions import ValidationError
                raise ValidationError({'parent_phone': 'رقم هاتف ولي الأمر غير صالح'})

    @property
    def subscription_status(self):
        """حالة الاشتراك: مدفوع أو متأخر"""
        from apps.finance.models import Payment
        last_payment = Payment.objects.filter(player=self).order_by('-date').first()
        if not last_payment:
            return 'overdue'
        # Assuming monthly subscription
        if (date.today() - last_payment.date).days > 30:
            return 'overdue'
        return 'paid'

    @property
    def attendance_rate(self):
        """نسبة الحضور"""
        from apps.attendance.models import Attendance
        total = Attendance.objects.filter(player=self).count()
        if total == 0:
            return 0
        present = Attendance.objects.filter(player=self, status='present').count()
        return round((present / total) * 100, 1)

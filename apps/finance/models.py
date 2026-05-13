from django.db import models
from django.conf import settings

class Payment(models.Model):
    """دفعة مالية من لاعب"""
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'كاش'),
        ('transfer', 'تحويل'),
    ]

    player = models.ForeignKey('players.Player', on_delete=models.CASCADE,
                               related_name='payments', verbose_name='اللاعب')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='المبلغ')
    date = models.DateField(verbose_name='تاريخ الدفع')
    description = models.CharField(max_length=300, blank=True, verbose_name='الوصف')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES,
                                      default='cash', verbose_name='طريقة الدفع')
    received_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                     null=True, verbose_name='استلمها')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'دفعة'
        verbose_name_plural = 'المدفوعات'
        ordering = ['-date']
        indexes = [
            models.Index(fields=['player', 'date']),
            models.Index(fields=['date']),
            models.Index(fields=['payment_method']),
            models.Index(fields=['amount']),
        ]

    def clean(self):
        super().clean()
        if self.amount is not None and self.amount <= 0:
            from django.core.exceptions import ValidationError
            raise ValidationError({'amount': 'المبلغ يجب أن يكون أكبر من صفر'})

    def __str__(self):
        return f"{self.player.full_name} - {self.amount} ({self.date})"


class Expense(models.Model):
    """مصروف"""
    CATEGORY_CHOICES = [
        ('equipment', 'معدات'),
        ('rent', 'إيجار'),
        ('salary', 'رواتب'),
        ('utilities', 'خدمات'),
        ('transport', 'مواصلات'),
        ('other', 'أخرى'),
    ]

    title = models.CharField(max_length=200, verbose_name='وصف المصروف')
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='المبلغ')
    date = models.DateField(verbose_name='التاريخ')
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='other',
                                verbose_name='التصنيف')
    notes = models.TextField(blank=True, verbose_name='ملاحظات')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'مصروف'
        verbose_name_plural = 'المصروفات'
        ordering = ['-date']
        indexes = [
            models.Index(fields=['date']),
            models.Index(fields=['category']),
            models.Index(fields=['amount']),
            models.Index(fields=['date', 'category']),
        ]

    def clean(self):
        super().clean()
        if self.amount is not None and self.amount <= 0:
            from django.core.exceptions import ValidationError
            raise ValidationError({'amount': 'المبلغ يجب أن يكون أكبر من صفر'})

    def __str__(self):
        return f"{self.title} - {self.amount}"

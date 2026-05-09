from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    """مستخدم النظام مع الأدوار"""
    ROLE_CHOICES = [
        ('admin', 'مدير'),
        ('coach', 'مدرب'),
        ('accountant', 'محاسب'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='admin', verbose_name='الدور')
    phone = models.CharField(max_length=20, blank=True, verbose_name='رقم الهاتف')
    avatar = models.ImageField(upload_to='avatars/', blank=True, verbose_name='الصورة الشخصية')

    class Meta:
        verbose_name = 'مستخدم'
        verbose_name_plural = 'المستخدمون'

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

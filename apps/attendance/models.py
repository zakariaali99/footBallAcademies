from django.db import models
from django.conf import settings

class Attendance(models.Model):
    """سجل الحضور اليومي"""
    STATUS_CHOICES = [
        ('present', 'حاضر'),
        ('absent', 'غائب'),
        ('late', 'متأخر'),
        ('excused', 'غياب بعذر'),
    ]

    player = models.ForeignKey('players.Player', on_delete=models.CASCADE,
                               related_name='attendances', verbose_name='اللاعب')
    date = models.DateField(verbose_name='التاريخ')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, verbose_name='الحالة')
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE,
                              verbose_name='المجموعة')
    training = models.ForeignKey('training.Training', on_delete=models.SET_NULL,
                                 null=True, blank=True, verbose_name='التدريب')
    notes = models.TextField(blank=True, verbose_name='ملاحظات')
    recorded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                     null=True, verbose_name='سُجّل بواسطة')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'سجل حضور'
        verbose_name_plural = 'سجلات الحضور'
        unique_together = ['player', 'date', 'training']
        ordering = ['-date']
        indexes = [
            models.Index(fields=['player', 'date']),
            models.Index(fields=['group', 'date']),
            models.Index(fields=['date']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"{self.player.full_name} - {self.date} ({self.get_status_display()})"

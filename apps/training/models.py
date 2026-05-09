from django.db import models
from django.conf import settings

class Training(models.Model):
    """جلسة تدريبية"""
    title = models.CharField(max_length=200, verbose_name='عنوان التدريب')
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE,
                              related_name='trainings', verbose_name='المجموعة')
    date = models.DateField(verbose_name='التاريخ')
    start_time = models.TimeField(verbose_name='وقت البداية')
    end_time = models.TimeField(verbose_name='وقت النهاية')
    coach = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                              null=True, blank=True,
                              limit_choices_to={'role': 'coach'},
                              verbose_name='المدرب')
    field_name = models.CharField(max_length=100, blank=True, verbose_name='الملعب')
    notes = models.TextField(blank=True, verbose_name='ملاحظات التدريب')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'تدريب'
        verbose_name_plural = 'التدريبات'
        ordering = ['-date', '-start_time']

    def __str__(self):
        return f"{self.title} - {self.group.name} ({self.date})"

from django.db import models
from django.conf import settings

class Group(models.Model):
    """نموذج المجموعة / الفئة العمرية"""
    name = models.CharField(max_length=100, verbose_name='اسم المجموعة')
    age_from = models.PositiveIntegerField(verbose_name='العمر من')
    age_to = models.PositiveIntegerField(verbose_name='العمر إلى')
    coach = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                              null=True, blank=True,
                              limit_choices_to={'role': 'coach'},
                              related_name='coached_groups',
                              verbose_name='المدرب')
    description = models.TextField(blank=True, verbose_name='الوصف', null=True)
    is_active = models.BooleanField(default=True, verbose_name='نشط')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'مجموعة'
        verbose_name_plural = 'المجموعات'
        ordering = ['age_from']

    def __str__(self):
        return f"{self.name} ({self.age_from}-{self.age_to} سنة)"

    @property
    def player_count(self):
        return self.players.filter(status='active').count()

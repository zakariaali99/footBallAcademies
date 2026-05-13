from django.db import models

class Match(models.Model):
    """مباراة"""
    STATUS_CHOICES = [
        ('upcoming', 'قادمة'),
        ('finished', 'منتهية'),
        ('cancelled', 'ملغاة'),
    ]
    RESULT_CHOICES = [
        ('win', 'فوز'),
        ('loss', 'خسارة'),
        ('draw', 'تعادل'),
        ('pending', 'لم تبدأ'),
    ]

    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE,
                              related_name='matches', verbose_name='المجموعة')
    opponent = models.CharField(max_length=200, verbose_name='الفريق المنافس')
    date = models.DateField(verbose_name='التاريخ')
    time = models.TimeField(null=True, blank=True, verbose_name='الوقت')
    location = models.CharField(max_length=200, blank=True, verbose_name='المكان')
    our_score = models.PositiveIntegerField(default=0, verbose_name='أهدافنا')
    opponent_score = models.PositiveIntegerField(default=0, verbose_name='أهداف المنافس')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming',
                              verbose_name='حالة المباراة')
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, default='pending',
                              verbose_name='النتيجة')
    notes = models.TextField(blank=True, verbose_name='ملاحظات المدرب')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'مباراة'
        verbose_name_plural = 'المباريات'
        ordering = ['-date']
        indexes = [
            models.Index(fields=['group', 'date']),
            models.Index(fields=['status', 'date']),
            models.Index(fields=['opponent']),
        ]

    def __str__(self):
        return f"{self.group.name} vs {self.opponent} ({self.date})"

class MatchPlayerStat(models.Model):
    """إحصائيات لاعب في مباراة"""
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='player_stats')
    player = models.ForeignKey('players.Player', on_delete=models.CASCADE)
    goals = models.PositiveIntegerField(default=0, verbose_name='الأهداف')
    assists = models.PositiveIntegerField(default=0, verbose_name='التمريرات الحاسمة')
    played = models.BooleanField(default=True, verbose_name='شارك')

    class Meta:
        verbose_name = 'إحصائية لاعب'
        verbose_name_plural = 'إحصائيات اللاعبين'
        unique_together = ['match', 'player']

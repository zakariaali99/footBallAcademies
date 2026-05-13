import factory
from datetime import date, time
from django.conf import settings


class AttendanceFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'attendance.Attendance'

    date = date.today()
    status = 'present'

    @factory.post_generation
    def player(self, create, extracted, **kwargs):
        if extracted:
            self.player = extracted
        elif create:
            from apps.players.models import Player
            if not hasattr(self, '_player'):
                self._player = Player.objects.first()
            if self._player:
                self.player = self._player
                self.save()

    @factory.post_generation
    def group(self, create, extracted, **kwargs):
        if extracted:
            self.group = extracted
        elif create:
            from apps.groups.models import Group
            if not hasattr(self, '_group'):
                self._group = Group.objects.first()
            if self._group:
                self.group = self._group
                self.save()

    @factory.post_generation
    def training(self, create, extracted, **kwargs):
        if extracted:
            self.training = extracted
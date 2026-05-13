import factory
from datetime import date, timedelta
from django.conf import settings


class PlayerFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'players.Player'

    full_name = factory.Sequence(lambda n: f'Player {n}')
    birth_date = date(2010, 1, 1)
    phone = '+218912345678'
    parent_phone = '+218911111111'
    address = 'Test Address'
    status = 'active'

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
import factory
from datetime import date, time
from django.conf import settings


class TrainingFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'training.Training'

    title = factory.Sequence(lambda n: f'Training {n}')
    date = date.today()
    start_time = time(10, 0)
    end_time = time(12, 0)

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
    def coach(self, create, extracted, **kwargs):
        if extracted:
            self.coach = extracted
        elif create:
            from django.contrib.auth import get_user_model
            UserModel = get_user_model()
            if not hasattr(self, '_coach'):
                self._coach = UserModel.objects.filter(role='coach').first()
            if self._coach:
                self.coach = self._coach
                self.save()
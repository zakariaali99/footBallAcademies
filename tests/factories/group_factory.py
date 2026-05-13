import factory
from datetime import date
from django.conf import settings


class GroupFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'groups.Group'

    name = factory.Sequence(lambda n: f'Group {n}')
    age_from = 10
    age_to = 15
    is_active = True

    @factory.post_generation
    def coach(self, create, extracted, **kwargs):
        if extracted:
            self.coach = extracted
        elif create:
            User = settings.AUTH_USER_MODEL
            from django.contrib.auth import get_user_model
            UserModel = get_user_model()
            if not hasattr(self, '_coach_user'):
                self._coach_user = UserModel.objects.filter(role='coach').first()
            if self._coach_user:
                self.coach = self._coach_user
                self.save()
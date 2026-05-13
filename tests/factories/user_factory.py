import factory
from datetime import date, timedelta
from django.contrib.auth import get_user_model

User = get_user_model()


class UserFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f'user{n}')
    password = factory.PostGenerationMethodCall('set_password', 'testpass123')
    role = 'admin'
    is_active = True


class CoachUserFactory(UserFactory):
    role = 'coach'
    username = factory.Sequence(lambda n: f'coach{n}')


class AccountantUserFactory(UserFactory):
    role = 'accountant'
    username = factory.Sequence(lambda n: f'accountant{n}')
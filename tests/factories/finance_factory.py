import factory
from datetime import date, time
from django.db.models import Sum


class PaymentFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'finance.Payment'

    amount = 100.00
    date = date.today()
    payment_method = 'cash'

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


class ExpenseFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'finance.Expense'

    title = factory.Sequence(lambda n: f'Expense {n}')
    amount = 50.00
    date = date.today()
    category = 'other'
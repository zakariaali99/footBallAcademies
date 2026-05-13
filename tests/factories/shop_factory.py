import factory
from django.conf import settings


class ProductFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'shop.Product'

    name = factory.Sequence(lambda n: f'Product {n}')
    price = 25.00
    quantity = 10
    is_active = True


class SaleFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = 'shop.Sale'

    quantity = 1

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
    def product(self, create, extracted, **kwargs):
        if extracted:
            self.product = extracted
        elif create:
            from apps.shop.models import Product
            if not hasattr(self, '_product'):
                self._product = Product.objects.first()
            if self._product:
                self.product = self._product
                self.total_price = self.product.price * self.quantity
                self.save()
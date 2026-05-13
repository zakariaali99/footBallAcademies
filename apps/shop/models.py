from django.db import models
from django.conf import settings

class Product(models.Model):
    """منتج في المتجر"""
    name = models.CharField(max_length=200, verbose_name='اسم المنتج')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='السعر')
    quantity = models.PositiveIntegerField(default=0, verbose_name='الكمية المتاحة')
    description = models.TextField(blank=True, verbose_name='الوصف')
    icon = models.CharField(max_length=50, default='inventory_2', verbose_name='أيقونة')
    is_active = models.BooleanField(default=True, verbose_name='متاح')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'منتج'
        verbose_name_plural = 'المنتجات'
        indexes = [
            models.Index(fields=['is_active']),
            models.Index(fields=['name']),
        ]

    def clean(self):
        super().clean()
        if self.price is not None and self.price <= 0:
            from django.core.exceptions import ValidationError
            raise ValidationError({'price': 'السعر يجب أن يكون أكبر من صفر'})
        if self.quantity is not None and self.quantity < 0:
            from django.core.exceptions import ValidationError
            raise ValidationError({'quantity': 'الكمية لا يمكن أن تكون سالبة'})

    def __str__(self):
        return self.name


class Sale(models.Model):
    """عملية بيع"""
    player = models.ForeignKey('players.Player', on_delete=models.CASCADE,
                               related_name='purchases', verbose_name='اللاعب')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='المنتج')
    quantity = models.PositiveIntegerField(default=1, verbose_name='الكمية')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='الإجمالي')
    date = models.DateField(auto_now_add=True, verbose_name='تاريخ البيع')
    sold_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                null=True, verbose_name='البائع')

    class Meta:
        verbose_name = 'عملية بيع'
        verbose_name_plural = 'المبيعات'
        ordering = ['-date']
        indexes = [
            models.Index(fields=['player', 'date']),
            models.Index(fields=['product', 'date']),
            models.Index(fields=['date']),
        ]

    def __str__(self):
        return f"{self.product.name} x {self.quantity} - {self.player.full_name}"

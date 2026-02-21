from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255, unique=True, verbose_name='Название')
    model = models.CharField(max_length=255, null=True, blank=True, verbose_name='Модель')
    launch_date = models.DateField(null=True, blank=True, verbose_name='Дата выхода на рынок')

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} - {self.model}'


# class Contact(models.Model):
#     email = models.EmailField(verbose_name='email')
#     country = models.CharField(max_length=255, null=True, blank=True, verbose_name='Страна')
#     city = models.CharField(max_length=255, null=True, blank=True, verbose_name='Город')
#     street = models.CharField(max_length=255, null=True, blank=True, verbose_name='Улица')
#     house = models.CharField(max_length=30, null=True, blank=True, verbose_name='Дом')
#
#     class Meta:
#         verbose_name = 'Контакт'
#         verbose_name_plural = 'Контакты'
#         ordering = ['email']
#
#     def __str__(self):
#         return f'{self.email} - {self.country} - {self.city}'


class Supplier(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название')
    # contact = models.ForeignKey(
    #     Contact,
    #     on_delete=models.CASCADE,
    #     null=True,
    #     related_name='contacts',
    #     verbose_name='Контакты'
    # )
    products = models.ManyToManyField(
        Product,
        null=True,
        blank=True,
        related_name='products',
        verbose_name='Продукты'
    )
    supplier = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='suppliers',
        verbose_name='Поставщик'
    )

    email = models.EmailField(null=True, blank=True, verbose_name='email')
    country = models.CharField(max_length=255, null=True, blank=True, verbose_name='Страна')
    city = models.CharField(max_length=255, null=True, blank=True, verbose_name='Город')
    street = models.CharField(max_length=255, null=True, blank=True, verbose_name='Улица')
    house = models.CharField(max_length=30, null=True, blank=True, verbose_name='Дом')

    debt = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='Задолженность перед поставщиком')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    level = models.IntegerField(default=0, verbose_name='Уровень иерархии')

    class Meta:
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} ({self.country}, {self.city})'

    def save(self, *args, **kwargs):
        if self.supplier:
            self.level = self.supplier.level + 1
            super().save(*args, **kwargs)
        else:
            self.level = 0
            super().save(*args, **kwargs)

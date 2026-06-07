from django.db import models

class Category(models.Model):
    title = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Название'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )

    def __str__(self):
        return self.title

class Product(models.Model):
    title = models.CharField(
        max_length=100,
        verbose_name='Название'
    )

    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        verbose_name='Категория'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата добавления'
    )

    price = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        verbose_name='Стоимость'
    )

    stock = models.PositiveIntegerField(
        default=0,
        verbose_name='Остаток'
    )

    image = models.URLField(
        verbose_name='Изображение'
    )

    def __str__(self):
        return self.title
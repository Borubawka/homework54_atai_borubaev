from django.db import models
from django.utils.text import slugify
from django.urls import reverse

class Category(models.Model):
    title = models.CharField(
        max_length=100,
        unique=True,
        verbose_name='Название'
    )

    slug = models.SlugField(
        blank=True
    )

    description = models.TextField(
        blank=True,
        verbose_name='Описание'
    )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(
                self.title,
                allow_unicode=True
            )

        super().save(*args, **kwargs)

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

    def get_absolute_url(self):
        return reverse(
            'product',
            kwargs={
                'product_id': self.pk
            }
        )

    def __str__(self):
        return self.title
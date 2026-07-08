from django.db import models
from django.urls import reverse
from django.utils.text import slugify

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

class Cart(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='Товар'
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='Количество'
    )

    def __str__(self):
        return self.product.title

class Order(models.Model):
    customer_name = models.CharField(
        max_length=100,
        verbose_name='Имя пользователя'
    )

    phone = models.CharField(
        max_length=30,
        verbose_name='Телефон'
    )

    address = models.CharField(
        max_length=255,
        verbose_name='Адрес'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )

    products = models.ManyToManyField(
        Product,
        through='OrderItem'
    )

    def __str__(self):
        return self.customer_name

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name='Количество'
    )

    def __str__(self):
        return f'{self.order} - {self.product}'
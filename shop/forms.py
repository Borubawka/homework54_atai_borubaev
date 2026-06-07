from django import forms
from .models import Category

class ProductForm(forms.Form):

    title = forms.CharField(
        label='Название',
        max_length=100
    )

    description = forms.CharField(
        label='Описание',
        required=False,
        widget=forms.Textarea
    )

    category = forms.ModelChoiceField(
        label='Категория',
        queryset=Category.objects.all()
    )

    price = forms.DecimalField(
        label='Стоимость',
        max_digits=7,
        decimal_places=2
    )

    stock = forms.IntegerField(
        label='Остаток',
        min_value=0
    )

    image = forms.URLField(
        label='Изображение'
    )

class SearchForm(forms.Form):
     search = forms.CharField(
        required=False,
        label='Поиск'
    )
from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            'title',
            'description',
            'category',
            'price',
            'stock',
            'image',
        ]

class SearchForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='Поиск'
    )
from django import forms
from .models import Product, Order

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

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'customer_name',
            'phone',
            'address',
        ]


class SearchForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='Поиск'
    )
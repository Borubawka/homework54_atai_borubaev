from django.urls import path

from .views import (
    products_view,
    product_view,
    product_add_view,
    category_add_view,
)

urlpatterns = [
    path('', products_view, name='products'),
    path('products/<int:product_id>/', product_view, name='product'),
    path('products/add/', product_add_view, name='product_add'),
    path('categories/add/', category_add_view, name='category_add'),
]
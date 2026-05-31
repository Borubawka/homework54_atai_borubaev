from django.urls import path

from .views import (
    products_view,
    product_view,
    product_add_view,
    category_add_view,
    categories_view,
    category_edit_view,
    category_delete_view,
)

urlpatterns = [
    path('', products_view, name='products'),
    path('products/<int:product_id>/', product_view, name='product'),
    path('products/add/', product_add_view, name='product_add'),

    path('categories/', categories_view, name='categories'),
    path('categories/add/', category_add_view, name='category_add'),
    path('categories/<int:category_id>/edit/', category_edit_view, name='category_edit'),
    path('categories/<int:category_id>/delete/', category_delete_view, name='category_delete'),
]
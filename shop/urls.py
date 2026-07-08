from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
    category_add_view,
    categories_view,
    category_edit_view,
    category_delete_view,
    category_products_view,
)

urlpatterns = [
    path('', ProductListView.as_view(), name='products'),
    path('products/add/', ProductCreateView.as_view(), name='product_add'),
    path('products/<int:product_id>/', ProductDetailView.as_view(), name='product'),
    path('products/<int:product_id>/edit/', ProductUpdateView.as_view(), name='product_edit'),
    path('products/<int:product_id>/delete/', ProductDeleteView.as_view(), name='product_delete'),
    path('products/<slug:category_slug>/', category_products_view, name='category_products'),
    path('categories/', categories_view, name='categories'),
    path('categories/add/', category_add_view, name='category_add'),
    path('categories/<int:category_id>/edit/', category_edit_view, name='category_edit'),
    path('categories/<int:category_id>/delete/', category_delete_view, name='category_delete'),
]
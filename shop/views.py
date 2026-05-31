from django.shortcuts import render

def products_view(request):
    return render(request, 'shop/products.html')

def product_view(request, product_id):
    return render(request, 'shop/product.html')

def product_add_view(request):
    return render(request, 'shop/add_product.html')

def category_add_view(request):
    return render(request, 'shop/add_category.html')
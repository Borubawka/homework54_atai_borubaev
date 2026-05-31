from django.shortcuts import render, redirect
from .models import Product, Category

def products_view(request):
    products = Product.objects.all()

    return render(
        request,
        'shop/products.html',
        {
            'products': products
        }
    )

def product_view(request, product_id):
    product = Product.objects.get(id=product_id)

    return render(
        request,
        'shop/product.html',
        {
            'product': product
        }
    )


def product_add_view(request):
    return render(request, 'shop/add_product.html')


def category_add_view(request):

    if request.method == 'GET':
        return render(request, 'shop/add_category.html')

    title = request.POST.get('title')
    description = request.POST.get('description')

    Category.objects.create(
        title=title,
        description=description
    )

    return redirect('products')
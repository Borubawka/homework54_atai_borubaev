from django.shortcuts import render, redirect
from .models import Product, Category

def products_view(request):
    products = Product.objects.filter(
        stock__gte=1
    ).order_by(
        'category__title',
        'title'
    )

    return render(
        request,
        'shop/products.html',
        {
            'products': products
        }
    )

def product_view(request, product_id):
    product = Product.objects.get(
        id=product_id
    )

    return render(
        request,
        'shop/product.html',
        {
            'product': product
        }
    )

def product_add_view(request):

    if request.method == 'GET':

        categories = Category.objects.all()

        return render(
            request,
            'shop/add_product.html',
            {
                'categories': categories
            }
        )

    title = request.POST.get('title')
    description = request.POST.get('description')
    price = request.POST.get('price')
    image = request.POST.get('image')
    category_id = request.POST.get('category')

    category = Category.objects.get(id=category_id)

    product = Product.objects.create(
        title=title,
        description=description,
        category=category,
        price=price,
        image=image
    )

    return redirect('product', product_id=product.id)

def category_add_view(request):

    if request.method == 'GET':
        return render(
            request,
            'shop/add_category.html'
        )

    title = request.POST.get('title')
    description = request.POST.get('description')

    Category.objects.create(
        title=title,
        description=description
    )

    return redirect('products')

def categories_view(request):
    categories = Category.objects.all()

    return render(
        request,
        'shop/categories.html',
        {
            'categories': categories
        }
    )

def category_edit_view(request, category_id):

    category = Category.objects.get(
        id=category_id
    )

    if request.method == 'GET':

        return render(
            request,
            'shop/edit_category.html',
            {
                'category': category
            }
        )

    category.title = request.POST.get('title')
    category.description = request.POST.get('description')

    category.save()

    return redirect('categories')

def category_delete_view(request, category_id):

    category = Category.objects.get(
        id=category_id
    )

    category.delete()

    return redirect('categories')

def product_delete_view(request, product_id):

    product = Product.objects.get(
        id=product_id
    )

    product.delete()

    return redirect('products')


def product_edit_view(request, product_id):

    product = Product.objects.get(
        id=product_id
    )

    if request.method == 'GET':

        categories = Category.objects.all()

        return render(
            request,
            'shop/edit_product.html',
            {
                'product': product,
                'categories': categories
            }
        )

    product.title = request.POST.get('title')
    product.description = request.POST.get('description')
    product.price = request.POST.get('price')
    product.image = request.POST.get('image')

    category_id = request.POST.get('category')
    product.category = Category.objects.get(
        id=category_id
    )

    product.save()

    return redirect(
        'product',
        product_id=product.id
    )
from django.shortcuts import render, redirect
from .models import Product, Category
from .forms import ProductForm, SearchForm

def products_view(request):
    products = Product.objects.filter(
        stock__gte=1
    ).order_by(
        'category__title',
        'title'
    )

    search_form = SearchForm(request.GET)

    if search_form.is_valid():

        search = search_form.cleaned_data['search']

        if search:

            products = products.filter(
                title__icontains=search
            )

    return render(
        request,
        'shop/products.html',
        {
            'products': products,
            'search_form': search_form,
            'categories': Category.objects.all()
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

        form = ProductForm()

        return render(
            request,
            'shop/add_product.html',
            {
                'form': form
            }
        )

    form = ProductForm(request.POST)

    if not form.is_valid():

        return render(
            request,
            'shop/add_product.html',
            {
                'form': form
            }
        )

    product = Product.objects.create(
        title=form.cleaned_data['title'],
        description=form.cleaned_data['description'],
        category=form.cleaned_data['category'],
        price=form.cleaned_data['price'],
        stock=form.cleaned_data['stock'],
        image=form.cleaned_data['image']
    )

    return redirect(
        'product',
        product_id=product.id
    )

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

    if request.method == 'POST':

        product.delete()

        return redirect('products')

    return render(
        request,
        'shop/delete_product.html',
        {
            'product': product
        }
    )

def product_edit_view(request, product_id):

    product = Product.objects.get(
        id=product_id
    )

    if request.method == 'GET':

        form = ProductForm(
            initial={
                'title': product.title,
                'description': product.description,
                'category': product.category,
                'price': product.price,
                'stock': product.stock,
                'image': product.image
            }
        )

        return render(
            request,
            'shop/edit_product.html',
            {
                'form': form
            }
        )

    form = ProductForm(request.POST)

    if not form.is_valid():

        return render(
            request,
            'shop/edit_product.html',
            {
                'form': form
            }
        )

    product.title = form.cleaned_data['title']
    product.description = form.cleaned_data['description']
    product.category = form.cleaned_data['category']
    product.price = form.cleaned_data['price']
    product.stock = form.cleaned_data['stock']
    product.image = form.cleaned_data['image']

    product.save()

    return redirect(
        'product',
        product_id=product.id
    )

def category_products_view(
    request,
    category_slug
):
    category = Category.objects.get(
        slug=category_slug
    )

    products = Product.objects.filter(
        category=category,
        stock__gte=1
    ).order_by(
        'title'
    )

    search_form = SearchForm(
        request.GET
    )

    if search_form.is_valid():

        search = search_form.cleaned_data['search']

        if search:

            products = products.filter(
                title__icontains=search
            )

    return render(
        request,
        'shop/products.html',
        {
            'products': products,
            'search_form': search_form,
            'category': category,
            'categories': Category.objects.all()
        }
    )
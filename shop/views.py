from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .forms import ProductForm, SearchForm
from .models import Product, Category

class ProductListView(ListView):
    model = Product
    template_name = 'shop/products.html'
    context_object_name = 'products'
    paginate_by = 4

    def get_queryset(self):
        queryset = Product.objects.filter(
            stock__gte=1
        ).order_by(
            'category__title',
            'title'
        )

        self.search_form = SearchForm(
            self.request.GET
        )

        if self.search_form.is_valid():

            search = self.search_form.cleaned_data['search']

            if search:
                queryset = queryset.filter(
                    title__icontains=search
                )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['search_form'] = self.search_form
        context['categories'] = Category.objects.all()

        return context

class ProductDetailView(DetailView):
    model = Product
    template_name = 'shop/product.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'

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

    category = get_object_or_404(
        Category,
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

    category = get_object_or_404(
        Category,
        id=category_id
    )

    category.delete()

    return redirect('categories')

def category_products_view(
    request,
    category_slug
):
    category = get_object_or_404(
        Category,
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

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'shop/add_product.html'

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'shop/edit_product.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'

class ProductDeleteView(DeleteView):
    model = Product
    template_name = 'shop/delete_product.html'
    context_object_name = 'product'
    pk_url_kwarg = 'product_id'

    def get_success_url(self):
        return reverse_lazy('products')
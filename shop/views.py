from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.http import HttpResponseRedirect
from .forms import (ProductForm, SearchForm, OrderForm,)
from .models import (
    Product,
    Category,
    Cart,
    Order,
    OrderItem,
)
from decimal import Decimal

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

def cart_view(request):

    cart_items = Cart.objects.select_related(
        'product'
    )

    total_price = Decimal('0')

    for item in cart_items:
        item.total = item.product.price * item.quantity
        total_price += item.total

    return render(
        request,
        'shop/cart.html',
        {
            'cart_items': cart_items,
            'total_price': total_price,
        }
    )

def cart_add_view(request, product_id):
    if request.method != 'POST':
        return redirect(
            request.META.get(
                'HTTP_REFERER',
                'products'
            )
        )

    product = get_object_or_404(
        Product,
        id=product_id
    )

    if product.stock == 0:
        return redirect(
            request.META.get(
                'HTTP_REFERER',
                'products'
            )
        )

    quantity = request.POST.get(
        'quantity',
        1
    )

    try:
        quantity = int(quantity)
    except ValueError:
        quantity = 1

    if quantity < 1:
        quantity = 1

    cart_item = Cart.objects.filter(
        product=product
    ).first()

    if cart_item:

        new_quantity = cart_item.quantity + quantity

        if new_quantity > product.stock:
            cart_item.quantity = product.stock
        else:
            cart_item.quantity = new_quantity

        cart_item.save()

    else:

        if quantity > product.stock:
            quantity = product.stock

        Cart.objects.create(
            product=product,
            quantity=quantity
        )

    return redirect(
        request.META.get(
            'HTTP_REFERER',
            'products'
        )
    )

def cart_delete_view(request, cart_id):
    cart_item = get_object_or_404(
        Cart,
        id=cart_id
    )

    if request.method == 'POST':

        if cart_item.quantity > 1:

            cart_item.quantity -= 1
            cart_item.save()

        else:

            cart_item.delete()

    return redirect('cart')

class OrderCreateView(CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'shop/order_create.html'

    def form_valid(self, form):

        response = super().form_valid(form)

        cart_items = Cart.objects.select_related(
            'product'
        )

        for item in cart_items:

            OrderItem.objects.create(
                order=self.object,
                product=item.product,
                quantity=item.quantity,
            )

        cart_items.delete()

        return response

    def get_success_url(self):
        return reverse_lazy('products')
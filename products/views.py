from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from django.db.models import Q
from django.core.paginator import Paginator
from .forms import ProductFilterForm


def home(request):
    categories = Category.objects.filter(is_active=True)
    products = Product.objects.filter(is_active=True, category__is_active=True).order_by('-created_at', '-id')[:8]
    return render(request, 'home.html', {'categories': categories, 'products': products})


def product_list(request):
    products = Product.objects.filter(is_active=True, category__is_active=True).order_by('-created_at', '-id')
    form = ProductFilterForm(request.GET)

    if form.is_valid():
        data = form.cleaned_data
        q = data['q']
        category = data['category']
        min_price = data['min_price']
        max_price = data['max_price']
        available = data['available']
        sort = data['sort']

        if q:
            products = products.filter(Q(name__icontains=q) | Q(description__icontains=q))
        if category:
            products = products.filter(category=category)
        if min_price is not None:
            products = products.filter(price__gte=min_price)
        if max_price is not None:
            products = products.filter(price__lte=max_price)
        if available:
            products = products.filter(stock__gt=0)
        if sort == 'oldest':
            products = products.order_by('created_at', 'id')
        elif sort == 'price_asc':
            products = products.order_by('price', 'id')
        elif sort == 'price_desc':
            products = products.order_by('-price', 'id')

    paginator = Paginator(products, 6)
    page_number = form.cleaned_data.get('page') or 1
    if page_number > paginator.num_pages:
        form.add_error('page', 'شماره صفحه نامعتبر است.')
        page_number = 1
    page_obj = paginator.get_page(page_number)
    params = request.GET.copy()
    params.pop('page', None)
    context = {
        'form': form,
        'page_obj': page_obj,
        'total_products': paginator.count,
        'query_string': params.urlencode(),
    }
    return render(request, 'product_list.html', context)


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True, category__is_active=True)
    return render(request, 'product_detail.html', {'product': product})

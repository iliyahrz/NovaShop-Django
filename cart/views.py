from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages

from products.models import Product
from .models import Cart, CartItem
from .forms import CartUpdateForm

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    total = 0

    for item in items:
        total += item.total_price()

    context = {
        'cart': cart,
        'items': items,
        'total': total
    }

    return render(request, 'cart/cart.html', context)

@login_required
@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True, category__is_active=True)

    if product.stock < 1:
        messages.error(request, 'محصول ناموجود است.')
        return redirect('cart:detail')

    cart, created = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if not created:

        if item.quantity >= product.stock:
            messages.error(request, 'تعداد محصول بیشتر از موجودی انبار است.')
            return redirect('cart:detail')

        item.quantity += 1; item.save()

    messages.success(request, 'محصول به سبد خرید اضافه شد.')
    return redirect('cart:detail')

@login_required
@require_POST
def update_cart(request, item_id):
    item = get_object_or_404(CartItem,id=item_id, cart__user=request.user)
    form = CartUpdateForm(request.POST)

    if not item.product.is_active or not item.product.category.is_active:
        messages.error(request, 'این محصول غیرفعال است.')
        return redirect('cart:detail')

    if form.is_valid():
        quantity = form.cleaned_data['quantity']
        if quantity > item.product.stock:
            messages.error(request, 'تعداد واردشده بیشتر از موجودی انبار است.')

        else:
            item.quantity = quantity
            item.save()
            messages.success(request, 'تعداد محصول تغییر کرد.')
    else:
        messages.error(request, 'تعداد محصول باید یک عدد صحیح بزرگ‌تر از صفر باشد.')
    return redirect('cart:detail')

@login_required
@require_POST
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, 'محصول از سبد خرید حذف شد.')
    return redirect('cart:detail')


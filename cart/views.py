from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib import messages
from products.models import Product


def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys(), is_active=True, category__is_active=True)
    items = []
    total = 0

    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
        total += subtotal

    # Remove products that are no longer active or have been deleted.
    valid_ids = [str(product.id) for product in products]
    for key in list(cart):
        if key not in valid_ids:
            cart.pop(key)
            messages.warning(request, 'یک محصول دیگر قابل خرید نیست و از سبد حذف شد.')
    request.session['cart'] = cart

    return render(request, 'cart/detail.html', {'items': items, 'total': total})


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True, category__is_active=True)
    cart = request.session.get('cart', {})
    key = str(product.id)
    quantity = cart.get(key, 0) + 1

    if quantity > product.stock:
        messages.error(request, 'موجودی محصول کافی نیست.')
    else:
        cart[key] = quantity
        request.session['cart'] = cart
        messages.success(request, 'محصول به سبد خرید اضافه شد.')

    return redirect('cart:detail')


@require_POST
def update_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True, category__is_active=True)
    cart = request.session.get('cart', {})
    key = str(product.id)

    if key not in cart:
        return redirect('cart:detail')

    try:
        quantity = int(request.POST.get('quantity', ''))
    except (ValueError, TypeError):
        messages.error(request, 'تعداد باید عدد صحیح باشد.')
        return redirect('cart:detail')

    if quantity < 1 or quantity > product.stock:
        messages.error(request, 'تعداد باید بین یک و موجودی محصول باشد.')
    else:
        cart[key] = quantity
        request.session['cart'] = cart

    return redirect('cart:detail')


@require_POST
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)
    request.session['cart'] = cart
    return redirect('cart:detail')

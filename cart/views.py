from django.shortcuts import render, redirect, get_object_or_404
from items.models import Item
from django.contrib.auth.decorators import login_required
from .cart_utils import (
    add_item_to_cart,
    remove_item_from_cart,
    update_item_quantity,
    get_cart
)

def cart_list(request):
    cart = get_cart(request)
    cart_items = []
    total = 0

    for item_id, quantity in cart.items():
        try:
            product = Item.objects.get(id=item_id)
        except Item.DoesNotExist:
            continue
        item_total = product.price * quantity
        total += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'total_price': item_total
        })

    return render(request, "cart/cart.html", {'cart_items': cart_items, 'cart_total': total})


@login_required(login_url='login')
def add_to_cart(request, item_id):
    add_item_to_cart(request, item_id)
    return redirect('cart:list')

@login_required(login_url='login')
def remove_from_cart(request, item_id):
    remove_item_from_cart(request, item_id)
    return redirect('cart:list')

@login_required(login_url='login')
def update_cart(request, item_id):
    if request.method == "POST":
        quantity = int(request.POST.get('quantity', 1))
        update_item_quantity(request, item_id, quantity)
    return redirect('cart:list')


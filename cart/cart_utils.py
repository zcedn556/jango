CART_KEY = 'cart_items'

def get_cart(request):
    """Повертає словник {item_id: quantity}"""
    return request.session.get(CART_KEY, {})

def add_item_to_cart(request, item_id):
    cart = get_cart(request)
    if str(item_id) in cart:
        cart[str(item_id)] += 1
    else:
        cart[str(item_id)] = 1
    request.session[CART_KEY] = cart
    request.session.modified = True

def remove_item_from_cart(request, item_id):
    cart = get_cart(request)
    if str(item_id) in cart:
        del cart[str(item_id)]
        request.session[CART_KEY] = cart
        request.session.modified = True

def update_item_quantity(request, item_id, quantity):
    cart = get_cart(request)
    if quantity > 0:
        cart[str(item_id)] = quantity
    else:
        cart.pop(str(item_id), None)
    request.session[CART_KEY] = cart
    request.session.modified = True

def get_cart_count(request):
    return sum(get_cart(request).values())

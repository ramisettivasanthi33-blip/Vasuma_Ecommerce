from django.shortcuts import render, redirect, get_object_or_404
from .models import Cart
from products.models import Product


def bag(request):

    cart_items = Cart.objects.all()

    return render(request, 'cart/bag.html', {
        'cart_items': cart_items
    })


def add_to_bag(request, id):

    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(
        product=product,
        defaults={
            'quantity': 1
        }
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('bag')
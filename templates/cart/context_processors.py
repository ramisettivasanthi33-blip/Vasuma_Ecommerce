from .models import Cart

def cart_count(request):
    count = Cart.objects.count()
    return {
        'cart_count': count
    }
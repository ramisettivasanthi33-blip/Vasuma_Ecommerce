from django.shortcuts import render

def payment(request):
    return render(request, 'checkout/payment.html')


def success(request):
    return render(request, 'checkout/success.html')
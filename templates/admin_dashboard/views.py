from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

from products.models import Product
from orders.models import Order


def admin_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect("dashboard")

        return render(
            request,
            "admin_dashboard/login.html",
            {
                "error": "Invalid Username or Password"
            }
        )

    return render(
        request,
        "admin_dashboard/login.html"
    )


@login_required(login_url="admin_login")
def dashboard(request):

    total_products = Product.objects.count()

    total_orders = Order.objects.count()

    pending_orders = Order.objects.filter(
        status="Pending"
    ).count()

    dispatched_orders = Order.objects.filter(
        status="Dispatched"
    ).count()

    delivered_orders = Order.objects.filter(
        status="Delivered"
    ).count()

    context = {

        "total_products": total_products,

        "total_orders": total_orders,

        "pending_orders": pending_orders,

        "dispatched_orders": dispatched_orders,

        "delivered_orders": delivered_orders,

    }

    # Debugging Output
    print("========== DASHBOARD ==========")
    print("Total Products :", total_products)
    print("Total Orders :", total_orders)
    print("Pending Orders :", pending_orders)
    print("Dispatched Orders :", dispatched_orders)
    print("Delivered Orders :", delivered_orders)
    print("Context :", context)
    print("================================")

    return render(
        request,
        "admin_dashboard/dashboard.html",
        context
    )
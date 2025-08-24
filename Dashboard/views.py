from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from .models import Customers, Product, Payment
from django.db.models import Sum, F, Q, Count
import json
from django.contrib import messages
from django.conf import settings
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout,  authenticate
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from datetime import date, timedelta

from django.db.models import Sum, F

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")   # 👈 after login → dashboard
    else:
        form = AuthenticationForm()
    return render(request, "auth/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("login")

@login_required
def home(request):
    # Total Customers
    total_customers = Customers.objects.count()

    # Total Sales (sum of price * quantity of all products)
    total_sales = Product.objects.filter(customer__payment__is_paid=False).aggregate(
        total=Sum(F('price') * F('quantity'))
    )['total'] or 0

    # Pending Amount (only unpaid products, adjust if you track payment differently)
    pending_amount = Product.objects.filter(customer__payment__is_paid=False).aggregate(
        total=Sum(F('price') * F('quantity'))
    )['total'] or 0

    context = {
        "total_customers": total_customers,
        "total_sales": total_sales,
        "pending_amount": pending_amount,
    }
    return render(request, "my.html", context)     # MediMate dashboard

# logout
def logout_view(request):
    logout(request)
    return redirect("login")


def edit_customer(request, customer_id):
    customer = get_object_or_404(Customers, id=customer_id)

    if request.method == "POST":
        customer.cust_name = request.POST.get("cust_name")
        customer.number = request.POST.get("number")
        customer.address = request.POST.get("address")
        customer.save()
        return redirect("home")

    # Reuse add_customer.html but pre-fill form fields
    return render(request, "add_customer.html", {"customer": customer})


def delete_customer(request, customer_id):
    customer = get_object_or_404(Customers, id=customer_id)
    customer.delete()
    return redirect("home")



def add_customer(request):
    if request.method == "POST":
        Customers.objects.create(
            cust_name=request.POST.get("cust_name", "").strip(),
            number=request.POST.get("number", "").strip(),
            address=request.POST.get("address", "").strip(),
        )
        return redirect("add_customer")

    customers = Customers.objects.order_by("-id")
    return render(request, "add_customer.html", {"customers": customers})

def add_product(request):
    if request.method == "POST":
        product_name = request.POST['product_name']
        price = Decimal(request.POST['price'])   # convert to Decimal
        quantity = int(request.POST['quantity']) # convert to int
        customer_id = request.POST['customer']

        customer = Customers.objects.get(id=customer_id)

        # Save product
        product = Product.objects.create(
            product_name=product_name,
            price=price,
            quantity=quantity,
            customer=customer
        )

        # Example: due date = today + 7 days
        Payment.objects.create(
            customer=customer,
            amount_due=price * quantity,
            due_date=date.today() + timedelta(days=7),  # ✅ set value
            is_paid=False
        )

        return redirect("home")

    customers = Customers.objects.all()
    return render(request, "add_product.html", {"customers": customers})

def pending_payments(request):
    # Group products by customer and sum their pending amounts
    pending_customers = (
        Product.objects.filter(customer__payment__is_paid=False)
        .values('customer__cust_name', 'customer__number')
        .annotate(total_due=Sum('price'))
    )

    return render(request, 'pending_payments.html', {
        'pending': pending_customers
    })

def analytics(request):
    data = Product.objects.values("product_name").annotate(total=Count("customer"))
    labels = [d["product_name"] for d in data]
    totals = [d["total"] for d in data]

    return render(request, "analytics.html", {
        "labels_json": json.dumps(labels),
        "values_json": json.dumps(totals),
        "title": "Analytics"
    })

    return render(request, "analytics.html", {"chart_data": chart_data})
def search(request):
    query = request.GET.get("q")
    results = []

    if query:
        results = Customers.objects.filter(
            Q(cust_name__icontains=query) |
            Q(number__icontains=query) |
            Q(address__icontains=query)
        )

    return render(request, "search.html", {"results": results, "query": query})

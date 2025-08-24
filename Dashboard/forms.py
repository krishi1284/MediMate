from django import forms
from .models import Customers, Product, Payment

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customers
        fields = ['cust_name', 'number', 'address']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'price', 'quantity', 'customer']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['customer', 'amount_due', 'due_date', 'is_paid']

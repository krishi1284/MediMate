from django.db import models

from django.db import models

class Customers(models.Model):
    cust_name = models.CharField(max_length=100)
    number = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.cust_name


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    customer = models.ForeignKey(Customers, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.product_name


class Payment(models.Model):
    customer = models.ForeignKey(Customers, on_delete=models.CASCADE)
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    is_paid = models.BooleanField(default=False)
    

    def __str__(self):
        return f"{self.customer.cust_name} - {self.amount_due}"

    

# Create your models here.

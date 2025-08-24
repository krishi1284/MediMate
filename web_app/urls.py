"""
URL configuration for web_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Dashboard import views   # 👈 replace with your app name

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.login_view, name="login"),   # root → login
    path("home/", views.home, name="home"),     # dashboard
    path("logout/", views.logout_view, name="logout"),
    path("add-customer/", views.add_customer, name="add_customer"),
    path("add-product/", views.add_product, name="add_product"),
    path("pending-payments/", views.pending_payments, name="pending_payments"),
    path("analytics/", views.analytics, name="analytics"),
    path("search/", views.search, name="search"),
    path("edit-customer/<int:customer_id>/", views.edit_customer, name="edit_customer"),
    path("delete-customer/<int:customer_id>/", views.delete_customer, name="delete_customer")


]
from django.urls import path
from . import views
from .views import home, register_view, login_view, logout_view


urlpatterns = [
    path('', home, name="home"),
    path('add-customer/', views.add_customer, name='add_customer'),
    path('add-product/', views.add_product, name='add_product'),
    path('pending-payments/', views.pending_payments, name='pending_payments'),
    path('analytics/', views.analytics, name='analytics'),
    path('search/', views.search, name='search'),
    path("customers/<int:pk>/edit/", views.edit_customer, name="edit_customer"),
    path("customers/<int:pk>/delete/", views.delete_customer, name="delete_customer"),
    path('register/', views.register_view , name="register"),
    path('login/', views.login_view , name="login"),
    path('logout/', views.logout_view , name="logout"),
    

]
 

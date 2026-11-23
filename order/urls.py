from django.urls import path

from . import views

urlpatterns = [
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:product_id>/', views.update_cart, name='update_cart'),
    path('create/', views.create_order, name='create_order'),
    path('my_orders/', views.my_orders, name='my_orders'),
]

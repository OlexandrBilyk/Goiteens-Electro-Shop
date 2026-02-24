from django.urls import path
from . import views

urlpatterns = [
    path('', views.root, name='root'),
    path('products/', views.get_products, name='all_products'),
    path('products/<int:id>', views.get_product_detail, name='product_detail'),
    path('categories/', views.get_categories, name='all_categories'),
    path('categories/<int:id>', views.get_products_by_category, name='products_by_category'),
    path('cart/', views.get_cart, name='cart'),
    path('cart/<int:id>', views.add_to_cart, name='add_cart'),
    path('cart_remove_one/<int:id>', views.remove_one, name='remove_one'),
    path('cart_remove/<int:id>', views.remove, name='remove'),
    path('checkout/', views.checkout, name='checkout'),
    path('success/', views.success, name='success'),
    path('history/', views.history, name='history'),
]

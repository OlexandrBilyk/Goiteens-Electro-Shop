from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import Product, Category, Order, OrderHistory, OrderItem, OrderHistory, ShippingAddress
from .cart import SessionCart
from .forms import ShippingAddressForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_page
from django.core.mail import send_mail


@cache_page(60 * 5)
def get_products(request: HttpRequest):
    products = Product.objects.all()

    if products:
        return render(request, 'shop/products.html', {"products": products})


@cache_page(60 * 5)
def get_product_detail(request: HttpRequest, id: int):
    product = Product.objects.filter(id=id).first()

    if product:
        return render(request, 'shop/product-detail.html', {"product": product})


@cache_page(60 * 5)
def get_categories(request: HttpRequest):
    categories = Category.objects.all()

    if categories:
        return render(request, 'shop/categories.html', {'categories': categories})


@cache_page(60 * 5)
def get_products_by_category(request: HttpRequest, id):
    category = Category.objects.filter(id=id).first()
    products = Product.objects.filter(category=category)

    if products:
        return render(request, 'shop/products.html', {'products': products})


def get_cart(request: HttpRequest):
    cart = SessionCart(request)

    products = Product.objects.filter(id__in=cart.cart.keys())
    total = 0

    cart_items = []

    for p in products:
        amount = cart.cart[str(p.id)]['amount']
        total_price = (amount * p.price)
        total += total_price
        cart_items.append({
            'product': p,
            'amount': amount,
            'total_price': total_price,
        })
    
    return render(request, 'shop/cart.html', {'cart_items': cart_items, 'total': total})


def add_to_cart(request: HttpRequest, id: int):
    cart = SessionCart(request)

    cart.add(id)

    return redirect('cart')


def remove_one(request: HttpRequest, id: int):
    cart = SessionCart(request)

    cart.remove_1(id)

    return redirect('cart')


def remove(request: HttpRequest, id: int):
    cart = SessionCart(request)

    cart.remove(id)

    return redirect('cart')


def checkout(request: HttpRequest):
    cart = SessionCart(request)
    
    products = Product.objects.filter(id__in=cart.cart.keys())
    total = 0

    cart_items = []

    for p in products:
        amount = cart.cart[str(p.id)]['amount']
        total_price = (amount * p.price)
        total += total_price
        cart_items.append({
            'product': p,
            'amount': amount,
            'total_price': total_price,
        })

    if request.method == 'POST':
        form = ShippingAddressForm(request.POST)

        order = Order.objects.create(status='В обробці', total_price=total)
        
        if form.is_valid():
            data = form.save(commit=False)
            order.status = 'Сплачено'
            order.save()
            for i in cart_items:
                orderItem = OrderItem.objects.create(order=order, product=i['product'], amount=i['amount'], price=i['total_price'])

            data.order = order
            data.save()

            if request.user.is_authenticated:
                OrderHistory.objects.create(
                    order=order,
                    user=request.user,
                )

            request.session['cart'] = {}           
            cart.save()

            
            message = f"""
            Вітаємо, {data.full_name}!

            Дякуємо за ваше замовлення в нашому інтернет-магазині 💙

            ━━━━━━━━━━━━━━━━━━━━━━
            📦 Деталі замовлення №{order.id}
            ━━━━━━━━━━━━━━━━━━━━━━

            Дата оформлення: {order.created_at.strftime('%d.%m.%Y %H:%M')}
            Статус: {order.status}

            Адреса доставки:
            Місто: {data.city}
            Адреса: {data.address}
            Поштовий індекс: {data.postal_code}

            ━━━━━━━━━━━━━━━━━━━━━━
            🛍️ Склад замовлення:
            ━━━━━━━━━━━━━━━━━━━━━━
            """

            for item in cart_items:
                message += f"""
            • {item['product'].name}
            Кількість: {item['amount']}
            Ціна: {item['total_price']} грн
            """

            message += f"""

            ━━━━━━━━━━━━━━━━━━━━━━
            💳 Загальна сума: {total} грн
            ━━━━━━━━━━━━━━━━━━━━━━

            Ваше замовлення вже передано в обробку.
            Наш менеджер зв'яжеться з вами у разі потреби.

            Якщо у вас виникли питання — відповідайте на цей лист.

            Дякуємо, що обрали нас ❤️
            Гарного вам дня!

            З повагою,
            Команда магазину
            """

            send_mail(
                subject=f'Ваше замовлення №{order.id} успішно оформлено',
                message=message,
                from_email='',
                recipient_list=[data.email],
            )

            return redirect('success')
    else:
        form = ShippingAddressForm()

        return render(request, 'shop/checkout.html', {'form': form, 'items': cart_items})
    

@cache_page(60 * 5)
def success(request: HttpRequest):
    return render(request, 'shop/success.html')


@cache_page(60 * 5)
def root(request: HttpRequest):
    return render(request, 'base.html')


@login_required
def history(request: HttpRequest):
    history = OrderHistory.objects.filter(user=request.user).all()

    return render(request, 'shop/history.html', {'history': history})
from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=40, verbose_name='Назва категорії')

    class Meta:
        verbose_name = 'Категорія'
        verbose_name_plural = 'Категорії'
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Назва продукту')
    description = models.TextField(verbose_name='Опис продукту')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Ціна продукту')
    image = models.ImageField(upload_to='shop/', verbose_name='Картинка продукту')
    sale = models.IntegerField(default=0, verbose_name='Скидка продукту')
    stock = models.IntegerField(verbose_name='Кількість продукту на складі')
    is_active = models.BooleanField(default=True, verbose_name='Наявність продукту')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Час створення продукту')

    category = models.ForeignKey(Category, on_delete=models.CASCADE) 

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукти'

    def __str__(self):
        return f"{self.name} - {self.price}"


class Order(models.Model):
    status = models.CharField(max_length=50, help_text='Оплачено | В обробці', verbose_name='Статус оплати')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Вартість замовлення')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Час створення продукту')

    class Meta:
        verbose_name = 'Замовлення'
        verbose_name_plural = 'Замовлення'

    def __str__(self):
        return f"{self.id} - {self.status}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Замовлення')
    product = models.ForeignKey(Product, on_delete=models.DO_NOTHING, verbose_name='Продукт')
    amount = models.PositiveIntegerField(verbose_name='Кількість товарів')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Вартість замовлення')

    class Meta:
        verbose_name = 'Річ замовлення'
        verbose_name_plural = 'Речі замовлення'

    def __str__(self):
        return f"{self.product.name} - {self.order.status}"


class ShippingAddress(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, verbose_name='Замовлення')
    email = models.EmailField(verbose_name='Пошта', null=True)
    full_name = models.CharField(max_length=100, verbose_name='Повне ім\'я', null=True)
    city = models.CharField(max_length=50, verbose_name="Назва міста")
    address = models.CharField(max_length=50, verbose_name='Адреса')
    postal_code = models.CharField(max_length=70, verbose_name="Код")
    
    class Meta:
        verbose_name = 'Адреса доставки'
        verbose_name_plural = 'Адреси доставки'

    def __str__(self):
        return self.city


class OrderHistory(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, verbose_name='Замовлення')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Користувач')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Час створення продукту')

    class Meta:
        verbose_name = 'Історія замовлень'
        verbose_name_plural = 'Історії замовлень'

    def __str__(self):
        return f"Історія замовлень {self.user.username}"

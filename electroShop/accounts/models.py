from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name='Користувач')
    
    avatar = models.ImageField(upload_to='auth/', blank=True, verbose_name='Аватар', null=True)
    born_date = models.DateField(verbose_name='Дата народження', blank=True, null=True)
    gender = models.CharField(max_length=50, verbose_name='Стать', blank=True, null=True)
    phone = models.CharField(max_length=100, help_text='+38-(000)-000-00-00', blank=True, null=True, verbose_name='Номер телефону')
    
    def __str__(self):
        return f"{self.user.email}"
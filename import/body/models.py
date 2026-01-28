from django.db import models
from django.core.validators import MinValueValidator

class Product(models.Model):
    sku = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Артикул"
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Наименование товара"
    )
    unit = models.CharField(
        max_length=20,
        default="шт.",
        verbose_name="Единица измерения"
    )
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Цена"
    )
    supplier = models.CharField(
        max_length=255,
        verbose_name="Поставщик"
    )
    manufacturer = models.CharField(
        max_length=255,
        verbose_name="Производитель"
    )
    category = models.CharField(
        max_length=255,
        verbose_name="Категория товара"
    )
    discount = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Действующая скидка"
    )
    stock_quantity = models.PositiveIntegerField(
        default=0,
        verbose_name="Кол-во на складе"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Описание товара"
    )
    photo = models.ImageField(
        upload_to='products/',
        blank=True,
        null=True,
        verbose_name="Фото"
    )

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"

    def __str__(self) -> str:
        return str(self.name)

class Order(models.Model):
    order_number = models.CharField(max_length=10, unique=True, verbose_name="Номер заказа")
    sku = models.CharField(max_length=255, verbose_name="Артикул заказа")
    order_date = models.DateField(null=True, blank=True, verbose_name="Дата заказа")
    delivery_date = models.DateField(verbose_name="Дата доставки")
    pickup_address = models.CharField(max_length=255, verbose_name="Адрес пункта выдачи")
    fullname = models.CharField(max_length=255, verbose_name="ФИО клиента")
    code = models.CharField(max_length=255, verbose_name="Код для получения")
    order_status = models.CharField(max_length=255, verbose_name="Статус заказа")

    def __str__(self) -> str:
        return str(self.order_number)

class User(models.Model):
  role_choices = [
    ('Администратор', 'Admin'),
    ('Менеджер', 'Manager'),
    ('Авторизированный клиент', 'Client'),
  ]

  fullname = models.CharField(max_length=255, verbose_name="ФИО")
  login = models.CharField(max_length=150, unique=True, verbose_name="Логин")
  password = models.CharField(max_length=128, verbose_name="Пароль")
  role = models.CharField(max_length=30, choices=role_choices, verbose_name="Роль сотрудника")
class PickupPoint(models.Model):
    zip_code = models.CharField(
        max_length=10,
        verbose_name="Почтовый индекс"
    )

    address = models.CharField(
        max_length=255,
        verbose_name="Полный адрес"
    )

    class Meta:
        verbose_name = "Пункт выдачи"
        verbose_name_plural = "Пункты выдачи"

    def __str__(self) -> str:
        return f"{self.zip_code} | {self.address}"
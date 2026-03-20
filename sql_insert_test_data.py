#!/usr/bin/env python
import os
import sys
import django

# Настройка Django
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "backend.settings")

django.setup()

from food.models import FoodCategory, Food

Food.objects.all().delete()
FoodCategory.objects.all().delete()

cat_napitki = FoodCategory.objects.create(
    name_ru="Напитки",
    name_en="Drinks",
    name_ch=None,
    order_id=10,
)

cat_vypechka = FoodCategory.objects.create(
    name_ru="Выпечка",
    name_en="Bakery",
    name_ch=None,
    order_id=20,
)

cat_soups = FoodCategory.objects.create(
    name_ru="Супы",
    name_en="Soups",
    name_ch=None,
    order_id=5,
)

cat_supercombo = FoodCategory.objects.create(
    name_ru="Суперскомбо",
    name_en="Supercombo",
    name_ch=None,
    order_id=6,
)

tea = Food.objects.create(
    category=cat_napitki,
    code=1,
    internal_code=100,
    name_ru="Чай",
    description_ru="Чай",
    is_vegan=False,
    is_special=False,
    cost="123.00",
    is_publish=True,
)

cola = Food.objects.create(
    category=cat_napitki,
    code=2,
    internal_code=200,
    name_ru="Кола",
    description_ru="Кола",
    is_vegan=False,
    is_special=False,
    cost="123.00",
    is_publish=True,
)

sprite = Food.objects.create(
    category=cat_napitki,
    code=3,
    internal_code=300,
    name_ru="Спрайт",
    description_ru="Спрайт",
    is_vegan=False,
    is_special=False,
    cost="123.00",
    is_publish=True,
)

baikal = Food.objects.create(
    category=cat_napitki,
    code=4,
    internal_code=400,
    name_ru="Байкал",
    description_ru="Байкал",
    is_vegan=False,
    is_special=False,
    cost="123.00",
    is_publish=True,
)

tea.additional.add(cola, sprite)

bread = Food.objects.create(
    category=cat_vypechka,
    code=10,
    internal_code=1000,
    name_ru="Хлеб",
    description_ru="Свежий багет",
    is_vegan=False,
    is_special=False,
    cost="150.00",
    is_publish=True,
)

cake = Food.objects.create(
    category=cat_vypechka,
    code=11,
    internal_code=1100,
    name_ru="Пирог",
    description_ru="Яблочный пирог",
    is_vegan=False,
    is_special=True,
    cost="200.00",
    is_publish=True,
)

desert = Food.objects.create(
    category=cat_vypechka,
    code=12,
    internal_code=1200,
    name_ru="Не опубликованный десерт",
    description_ru="Десерт",
    is_vegan=True,
    is_special=False,
    cost="100.00",
    is_publish=False,
)

combo_1 = Food.objects.create(
    category=cat_supercombo,
    code=20,
    internal_code=2000,
    name_ru="Комбо №1",
    description_ru="Неопубликованный сет",
    is_vegan=False,
    is_special=True,
    cost="300.00",
    is_publish=False,
)

combo_2 = Food.objects.create(
    category=cat_supercombo,
    code=21,
    internal_code=2100,
    name_ru="Комбо №2",
    description_ru="Неопубликованный сет",
    is_vegan=False,
    is_special=False,
    cost="350.00",
    is_publish=False,
)

print("Тестовые данные успешно добавлены.")

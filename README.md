## Меню ресторана

**Цель**: создать view с получением категорий с фильтрацией опубликованных блюд

**Stack**: Python, Django, PostgreSQL, Docker, Uvicorn

---

### Быстрый старт

1. Клонировать репозиторий
```
git clone https://github.com/ваш-репозиторий/название-проекта.git
```

2. Запуск через Docker
```
docker-compose up -d
```

---

### Положение
При первом запуске:
- Инициализируется БД `PostgreSQL`;
- Применяются миграции `python manage.py migrate`;
- Заполняются тестовые данные `sql_insert_test_data.py`;
- Запускается ASGI‑сервер через `uvicorn`.

После запуска API доступно по адресу `http://127.0.0.1:8000/api/v1/foods/`

Формат ответа:
```
[
    {
        "id": 1,
        "name_ru": "Напитки",
        "name_en": "Drinks",
        "name_ch": null,
        "order_id": 10,
        "foods": [
            {
                "internal_code": 100,
                "code": 1,
                "name_ru": "Чай",
                "description_ru": "Чай 100 гр",
                "description_en": null,
                "description_ch": null,
                "is_vegan": false,
                "is_special": false,
                "cost": "123.00",
                "additional": [200]
            },
            ...
        ]
    },
    ...
]
```

Выборка:
- В API попадают только блюда, у которых is_publish = True;
- Категории, в которых нет ни одного опубликованного блюда, не включаются в ответ.




import os
import sys
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
django.setup()

from items.models import Item

def add_test_items():
    """Добавляет тестовые товары в базу данных"""
    Item.objects.all().delete()
    items_data = [
        {
            'name': 'iPhone 15 Pro',
            'description': 'Новейший смартфон Apple с мощным процессором A17 Pro и камерой 48MP',
            'price': 999.99
        },
        {
            'name': 'MacBook Air M2',
            'description': 'Легкий и мощный ноутбук с процессором Apple M2 и дисплеем 13.6"',
            'price': 1199.99
        },
        {
            'name': 'AirPods Pro',
            'description': 'Беспроводные наушники с активным шумоподавлением и пространственным звуком',
            'price': 249.99
        },
        {
            'name': 'iPad Air',
            'description': 'Универсальный планшет с процессором M1 и дисплеем 10.9"',
            'price': 599.99
        },
        {
            'name': 'Apple Watch Series 9',
            'description': 'Умные часы с новейшими функциями здоровья и фитнеса',
            'price': 399.99
        }
    ]
    
    for item_data in items_data:
        item = Item.objects.create(**item_data)
        print(f"Добавлен товар: {item.name} - ${item.price}")
    
    print(f"\nВсего добавлено товаров: {Item.objects.count()}")
    print("\nТеперь вы можете:")
    print("1. Открыть http://127.0.0.1:8000/admin/ (логин: admin, пароль: admin)")
    print("2. Просмотреть товары по адресу http://127.0.0.1:8000/item/1/")

if __name__ == '__main__':
    add_test_items() 
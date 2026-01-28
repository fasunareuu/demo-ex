import os
import csv
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop.settings')
django.setup()

from body.models import Product

def import_csv():
    file_path = 'Tovar.csv'

    with open(file_path, mode='r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter=';')

        for count, row in enumerate(reader, 1):
            if not row.get('Артикул'):
                continue

            try:
                price = row.get('Цена') or 0
                discount = row.get('Действующая скидка') or 0
                stock = row.get('Кол-во на складе') or 0

                Product.objects.update_or_create(
                    sku=row['Артикул'],
                    defaults={
                        'name': row['Наименование товара'],
                        'unit': row['Единица измерения'] or 'шт.',
                        'price': price,
                        'supplier': row['Поставщик'],
                        'manufacturer': row['Производитель'],
                        'category': row['Категория товара'],
                        'discount': discount,
                        'stock_quantity': stock,
                        'description': row.get('Описание товара', ''),
                        'photo': row.get('Фото', ''),
                    }
                )
                print(f"[{count}] Импортирован: {row['Артикул']}")

            except Exception as e:
                print(f"Ошибка в строке {count} ({row.get('Артикул')}): {e}")

if __name__ == '__main__':
    import_csv()
    print("Импорт завершен!")
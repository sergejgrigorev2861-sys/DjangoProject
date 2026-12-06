from django.core.management.base import BaseCommand
from catalog.models import Category, Product


class Command(BaseCommand):
    help = 'Загружает тестовые данные в базу данных'

    def handle(self, *args, **options):
        # 1. Удаляем все существующие данные
        self.stdout.write('Удаляем старые данные...')
        Product.objects.all().delete()
        Category.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('Данные удалены.'))

        # 2. Создаем новые тестовые данные
        self.stdout.write('Создаем новые данные...')

        cat1 = Category.objects.create(name='Электроника', description='Смартфоны, ноутбуки, наушники')
        cat2 = Category.objects.create(name='Одежда', description='Футболки, джинсы, куртки')

        Product.objects.create(name='Смартфон X', description='Отличный телефон', price=25000, category=cat1)
        Product.objects.create(name='Ноутбук Y', description='Мощный ноутбук', price=75000, category=cat1)
        Product.objects.create(name='Футболка Z', description='Хлопковая футболка', price=1500, category=cat2)

        self.stdout.write(self.style.SUCCESS('Тестовые данные успешно загружены!'))

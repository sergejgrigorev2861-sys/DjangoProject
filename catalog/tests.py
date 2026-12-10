from django.test import TestCase
from django.core.cache import cache
from .models import Category, Product
from .services import get_products_by_category

class CategoryServiceTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Тестовая категория')
        self.product1 = Product.objects.create(name='Товар 1', price=100, category=self.category)
        self.product2 = Product.objects.create(name='Товар 2', price=200, category=self.category)

    def test_get_products_by_category(self):
        products = get_products_by_category(self.category.id)
        self.assertEqual(products.count(), 2)
        self.assertIn(self.product1, products)
        self.assertIn(self.product2, products)

    def test_cache_key_category(self):
        # Проверяем, что ключ кеша формируется правильно
        cache_key = f'category_{self.category.id}'
        # Имитируем вызов вьюшки, чтобы кеш записался
        from django.urls import reverse
        self.client.get(reverse('catalog:category_products', args=[self.category.id]))
        # Проверяем, что в кеше есть данные
        cached_data = cache.get(cache_key)
        self.assertIsNotNone(cached_data)

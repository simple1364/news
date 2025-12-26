from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from products.models import Category, Product

User = get_user_model()


class ProductTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='admin',
            email='admin@example.com',
            password='admin123',
            role='admin'
        )
        self.category = Category.objects.create(name='手办', description='动漫手办')
        self.product_data = {
            'name': '测试商品',
            'description': '这是一个测试商品',
            'category': self.category.id,
            'price': '99.99',
            'stock': 100,
            'stock_threshold': 10,
            'anime_ip': '测试IP',
            'status': 'active'
        }

    def test_create_product(self):
        """测试创建商品"""
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/products/products/', self.product_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 1)

    def test_list_products(self):
        """测试商品列表"""
        Product.objects.create(
            name='测试商品',
            description='描述',
            category=self.category,
            price=99.99,
            stock=100,
            created_by=self.user
        )
        response = self.client.get('/api/products/products/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data.get('results', [])), 1)

    def test_product_low_stock(self):
        """测试库存预警"""
        product = Product.objects.create(
            name='低库存商品',
            description='描述',
            category=self.category,
            price=99.99,
            stock=5,
            stock_threshold=10,
            created_by=self.user
        )
        self.assertTrue(product.is_low_stock())







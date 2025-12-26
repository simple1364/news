from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from products.models import Product, Category
from orders.models import Order

User = get_user_model()


class OrderTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(name='手办')
        self.product = Product.objects.create(
            name='测试商品',
            description='描述',
            category=self.category,
            price=99.99,
            stock=100,
            status='active',
            created_by=self.user
        )

    def test_create_order(self):
        """测试创建订单"""
        self.client.force_authenticate(user=self.user)
        order_data = {
            'items': [
                {'product_id': self.product.id, 'quantity': 2}
            ],
            'shipping_address': '测试地址',
            'shipping_name': '测试姓名',
            'shipping_phone': '13800138000'
        }
        response = self.client.post('/api/orders/orders/', order_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        # 验证库存已扣减
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 98)

    def test_pay_order(self):
        """测试支付订单"""
        order = Order.objects.create(
            user=self.user,
            total_amount=199.98,
            shipping_address='测试地址',
            shipping_name='测试姓名',
            shipping_phone='13800138000',
            status='pending'
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.post(f'/api/orders/orders/{order.id}/pay/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        order.refresh_from_db()
        self.assertEqual(order.status, 'paid')







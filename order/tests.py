from django.test import TestCase
from django.contrib.auth import get_user_model
from django.core.cache import cache
from decimal import Decimal
from product.models import Product
from .models import Order, OrderItem
from .service import get_user_ordered_items
from rest_framework.test import APIClient
from rest_framework import status
from django.urls import reverse

User = get_user_model()

class OrderSystemTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            email='test@example.com',
            first_name='Test',
            last_name='User',
            password='password123'
        )
        self.client.force_authenticate(user=self.user)
        
        self.product1 = Product.objects.create(
            product_name='Laptop',
            description='A high-end laptop',
            price=Decimal('1000.00'),
            quantity=10
        )
        self.product2 = Product.objects.create(
            product_name='Mouse',
            description='Wireless mouse',
            price=Decimal('50.00'),
            quantity=50
        )

    def test_order_creation_nested(self):
        url = reverse('order-create')
        data = {
            'items': [
                {'product': self.product1.id, 'quantity': 1},
                {'product': self.product2.id, 'quantity': 2}
            ]
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.count(), 2)
        
        order = Order.objects.first()
        self.assertEqual(order.user, self.user)
        self.assertTrue(order.order_id.startswith('ORD-'))

    def test_user_specific_cache(self):
        # Create a delivered order for the user
        order = Order.objects.create(user=self.user, status=Order.OrderStatus.DELIVERED)
        OrderItem.objects.create(order=order, product=self.product1, quantity=1)
        
        # Call service
        items = get_user_ordered_items(self.user)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].product, self.product1)
        
        # Check cache
        cache_key = f'user_{self.user.id}_ordered_items'
        cached_data = cache.get(cache_key)
        self.assertIsNotNone(cached_data)
        
        # Create another user and check their cache is empty/different
        other_user = User.objects.create_user(
            email='other@example.com',
            first_name='Other',
            last_name='User',
            password='password123'
        )
        other_items = get_user_ordered_items(other_user)
        self.assertEqual(len(other_items), 0)
        
        other_cache_key = f'user_{other_user.id}_ordered_items'
        self.assertEqual(len(cache.get(other_cache_key)), 0)

    def test_total_price_calculation_in_task(self):
        from .task import generate_invoice
        
        order = Order.objects.create(user=self.user)
        OrderItem.objects.create(order=order, product=self.product1, quantity=1)
        OrderItem.objects.create(order=order, product=self.product2, quantity=2)
        
        # Run task synchronously for testing
        generate_invoice(order.id)
        
        order.refresh_from_db()
        expected_total = Decimal('1000.00') + (Decimal('50.00') * 2)
        self.assertEqual(order.total_price, expected_total)
        self.assertTrue(order.invoice.name.startswith('invoices/invoice_'))

    def test_ordered_products_list_view(self):
        # Create a delivered order
        order = Order.objects.create(user=self.user, status=Order.OrderStatus.DELIVERED)
        OrderItem.objects.create(order=order, product=self.product1, quantity=1)
        
        url = reverse('ordered-products')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['product_name'], 'Laptop')

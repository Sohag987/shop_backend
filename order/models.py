from django.db import models
from users.models import MyCustomUser
from product.models import Product 
import uuid

def generate_order_id():
    return f"ORD-{uuid.uuid4().hex[:10].upper()}"

class Order(models.Model):
    class OrderStatus(models.TextChoices):
        PENDING = 'pending', 'Pending'
        PROCESSING = 'processing', 'Processing'
        SHIPPED = 'shipped', 'Shipped'
        DELIVERED = 'delivered', 'Delivered'
        CANCELLED = 'cancelled', 'Cancelled'

    user = models.ForeignKey(MyCustomUser, related_name='orders', on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    order_id = models.CharField(max_length=50, unique=True, editable=False)
    invoice = models.FileField(upload_to='invoices/', blank=True, null=True)
    status = models.CharField(max_length=50, choices=OrderStatus.choices, default=OrderStatus.PENDING)

    def save(self, *args, **kwargs):
        if not self.order_id:
            self.order_id = generate_order_id()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name_plural = "ORDERS"
        ordering = ['-created_at']

    def __str__(self):
        return self.order_id
    

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, related_name="order_items", on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name_plural = "Order Items"
        ordering = ["order"]

    def __str__(self):
        return f"{self.order.order_id} - {self.product.product_name}"

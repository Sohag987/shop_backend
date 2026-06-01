from rest_framework import serializers 
from .models import Order, OrderItem
from product.models import Product
from product.serializers import productSerializers
from users.serializer import userSerializer
from django.db import transaction

class OrderItemSerializer(serializers.ModelSerializer):
    product_details = productSerializers(source='product', read_only=True)
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_details', 'quantity']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    user = userSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'order_id', 'user', 'total_price', 'status', 'created_at', 'items', 'invoice']
        read_only_fields = ['order_id', 'total_price', 'status', 'created_at', 'invoice']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        with transaction.atomic():
            order = Order.objects.create(**validated_data)
            for item_data in items_data:
                OrderItem.objects.create(order=order, **item_data)
        return order

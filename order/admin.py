from django.contrib import admin
from .models import Order, OrderItem 

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["order_id", "user", "total_price", "status", "invoice","created_at"]
    list_filter = ["status", "created_at"]
    search_fields = ["order_id", "user__email"]
    inlines = [OrderItemInline]

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ["order", "product", "quantity"]
    search_fields = ["order__order_id", "product__product_name"]

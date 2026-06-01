from django.contrib import admin
from .models import Product 

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=["product_name","description","price","quantity"]
    search_fields=['product_name']
    




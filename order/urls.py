from django.urls import path
from .views import OrderedProductsListView, OrderCreateView

urlpatterns = [
    path('ordered-products/', OrderedProductsListView.as_view(), name='ordered-products'),
    path('create/', OrderCreateView.as_view(), name='order-create'),
]

from rest_framework.generics import CreateAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated 
from django.db import transaction
from .service import get_user_ordered_items
from .serializer import OrderSerializer
from .models import Order
from .task import generate_invoice 
from product.serializers import productSerializers

class OrderedProductsListView(ListAPIView):
    serializer_class = productSerializers  
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # This view returns products that have been delivered to the user
        ordered_items = get_user_ordered_items(self.request.user)
        return [item.product for item in ordered_items]
    
class OrderCreateView(CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer 
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        with transaction.atomic():
            order = serializer.save(user=self.request.user)
            # Call synchronously for development to ensure invoice is generated without Celery worker
            transaction.on_commit(lambda: generate_invoice(order.id))

# Keep the old class names if they were used elsewhere
class allOrderedProducts(OrderedProductsListView):
    pass

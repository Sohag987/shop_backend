from django.core.cache import cache 
from .models import Order, OrderItem 

def get_user_ordered_items(user):
    cache_key = f'user_{user.id}_ordered_items'
    ordered_items = cache.get(cache_key) 

    if ordered_items is None:
        ordered_items = OrderItem.objects.filter(
            order__user=user,
            order__status=Order.OrderStatus.DELIVERED
        ).select_related('product').order_by('-order__created_at')
        cache.set(cache_key, list(ordered_items), timeout=5*60)

    return ordered_items 

def allOrderItem(user):
    """Alias for get_user_ordered_items to maintain backward compatibility."""
    return get_user_ordered_items(user)

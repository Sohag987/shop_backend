# this file is for caching 
from .selector import get_all_products,single_with_slug 
from django.core.cache import cache 

ALL_BOOK_CACHE_KEY  = 'all_books'

def allProductWithCache():
    
    products = cache.get(ALL_BOOK_CACHE_KEY) 

    if not products:
        products = get_all_products()
        cache.set(ALL_BOOK_CACHE_KEY,products,timeout=10*60)

    return products 

def oneProductWithCache(slug):
    SINGLE_PRODUCT_KEY = f"PRODUCT-{slug}"
    product = cache.get(SINGLE_PRODUCT_KEY)

    if not product:
        product = single_with_slug(slug=slug)
        cache.set(SINGLE_PRODUCT_KEY,product,timeout=10*60)
    return product 


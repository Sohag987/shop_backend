from  .models import Product 

def get_all_products():
    return Product.objects.all() 

def single_with_slug(slug):
    return Product.objects.get(slug=slug)
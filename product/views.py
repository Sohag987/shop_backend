from rest_framework.generics import ListAPIView ,RetrieveAPIView 
from rest_framework.response import Response 
from .serializers import productSerializers
from rest_framework.permissions import  AllowAny
from .service import allProductWithCache,oneProductWithCache 
from .pagination import ProductPagination
from  django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class allProductView(ListAPIView):
    serializer_class = productSerializers 
    permission_classes = [AllowAny]
    pagination_class = ProductPagination
    #queeyset 
    def get_queryset(self):
        return allProductWithCache()
    
    filter_backendsc=[DjangoFilterBackend,SearchFilter]
    search_fields =['product_name']
    filterset_fields=['product_name']



class SingleProductView(RetrieveAPIView):
    permission_classes = [AllowAny]
    serializer_class=productSerializers
    def get_object(self):
        slug = self.kwargs['slug']
        return oneProductWithCache(slug=slug)
     
    
    
from django.db import models
from autoslug import AutoSlugField
from tinymce.models import HTMLField 


class Product(models.Model):
    product_name = models.CharField(max_length=100)
    description = HTMLField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    image1=models.ImageField(upload_to="products/",blank=True,null=True)
    image2=models.ImageField(upload_to="products/",blank=True,null=True)
    image3=models.ImageField(upload_to="products/",blank=True,null=True)
    image4=models.ImageField(upload_to="products/",blank=True,null=True)
    image5=models.ImageField(upload_to="products/",blank=True,null=True)
    image6=models.ImageField(upload_to="products/",blank=True,null=True)
    slug  = AutoSlugField(populate_from="product_name",unique=True)

    class Meta:
        verbose_name_plural ="PRODUCT"
        ordering=["product_name"]

    def __str__(self):
        return self.product_name
    



   



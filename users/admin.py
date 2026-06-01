from django.contrib import admin
from .models import Address,MyCustomUser


@admin.register(Address)
class AdressAdmin(admin.ModelAdmin):
    search_fields =["user","district"]
    list_filter =['user','district']
    list_display=['user','district','division','detail']

@admin.register(MyCustomUser)
class UserAdmin(admin.ModelAdmin):
   list_display=['first_name','last_name','email','phone']
   search_fields=['email','phone']
   


   
  


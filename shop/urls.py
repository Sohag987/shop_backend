
from django.contrib import admin
from django.urls import path,include
from django.conf import settings 
from django.conf.urls.static import static 
from users.views import registerAPIview, UpdateAPIview, createAddressView, deleteAddressApiView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from product.views import allProductView,SingleProductView

urlpatterns = [
    path('tinymce/', include('tinymce.urls')),
    path('admin/', admin.site.urls),
    path('register/', registerAPIview.as_view()),
    path('userupdate/', UpdateAPIview.as_view()),
    path('address/create/', createAddressView.as_view()),
    path('address/delete/<slug:slug>/', deleteAddressApiView.as_view()),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('products/',allProductView.as_view()),
    path('products/<slug:slug>',SingleProductView.as_view()),
    path('order/', include('order.urls')),
]

urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)

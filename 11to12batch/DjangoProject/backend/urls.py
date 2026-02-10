from django.urls import path
from .views import *

urlpatterns=[
    path('home/',HomePage),
     path('contact/',ContactPage),
      path('about/',AboutPage),
       path('service/',ServicePage),
       path('products/add/',ProductsAdd),
       path('products/',AllProducts),
       path('products/delete/<int:id>/',DeleteProducts,name='product_delete'),
       path('products/update/<int:id>/',ProductsUpdate,name='product_update')
]
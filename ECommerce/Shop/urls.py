from django.urls import path
from .views import temp_view,category_list,category_detail,product_detail,all_product,logout_view

urlpatterns = [
    path('view-temp/', temp_view, name='view-temp'),
    path('categories/',category_list, name="categories"),
    path('categories/<str:name>/', category_detail, name='category-detail'),
    path('products/<str:name>/',product_detail, name='product-detail'),
    path('products/',all_product, name='all-products'),
    path('logout/',logout_view, name='logout'),
]

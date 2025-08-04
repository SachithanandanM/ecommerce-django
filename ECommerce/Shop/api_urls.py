from django.urls import path
from .views import CategoryListView,CategoryDetailView,ProductDetailView,AllProductView, search_type_view

urlpatterns = [
    path('categories/', CategoryListView.as_view(),name='api-category-list'),
    path('categories/<str:name>/', CategoryDetailView.as_view(), name='api-category-detail'),
    path("products/<str:name>/", ProductDetailView.as_view(), name="api-product-detail"),
    path("products/", AllProductView.as_view(), name='api-all-products'),
    path("search/", search_type_view, name="search-type"),
]
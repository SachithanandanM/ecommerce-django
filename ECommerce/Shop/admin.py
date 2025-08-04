from django.contrib import admin
from .models import Category, Products

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=['id',"name","description","updated_at"]

@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    list_display=['id','name','description','price','quantity','category']
from django.contrib import admin
from .models import Product, CartModel

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'pname', 'pcategory']

class CartModelAdmin(admin.ModelAdmin):
    list_display = ['id', 'host', 'pname', 'quantity', 'totalprice']

admin.site.register(Product, ProductAdmin)
admin.site.register(CartModel, CartModelAdmin)
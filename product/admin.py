from django.contrib import admin

# Register your models here.


from .models import Product ,ProductImage,Brand ,Review

class productimagesinline(admin.TabularInline):
    model = ProductImage

class ProductAdmin(admin.ModelAdmin):
    inlines =[productimagesinline]


admin.site.register(Product,ProductAdmin)

admin.site.register(ProductImage)

admin.site.register(Brand)

admin.site.register(Review)



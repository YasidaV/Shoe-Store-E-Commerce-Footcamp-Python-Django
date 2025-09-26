from django.contrib import admin
from.models import  *

# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug':('category_name',)}
    list_display = ('category_name', 'slug',)

class WomenCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',)}  # Use the correct field name
    list_display = ('category_name', 'slug',)

class SportCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('category_name',)}  # Use the correct field name
    list_display = ('category_name', 'slug',)
    
class catA(admin.ModelAdmin):
    prepopulated_fields = {'slug':('name',)}
    list_display = ('name', 'slug',)

class catB(admin.ModelAdmin):
    prepopulated_fields = {'slug':('name',)}
    list_display = ('name', 'slug',)



      
admin.site.register(Category, CategoryAdmin)
admin.site.register(WomenCategory,WomenCategoryAdmin)
admin.site.register(SportCategory,SportCategoryAdmin)
admin.site.register(Product,catA)
admin.site.register(WomenProduct,catB)

admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Profile)


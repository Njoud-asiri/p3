from django.contrib import admin
from .models import Product  # استيراد النموذج من models.py

# تسجيل النموذج في لوحة التحكم
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'created_at')  # الأعمدة المعروضة
    search_fields = ('name',)                       # البحث بالاسم فقط

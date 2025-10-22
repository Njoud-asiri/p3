from django.contrib import admin
from .models import UserProfile  # استيراد النموذج من models.py

# تسجيل النموذج في لوحة التحكم
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at')  # الأعمدة المعروضة في الجدول
    search_fields = ('name', 'email')               # شريط بحث بسيط

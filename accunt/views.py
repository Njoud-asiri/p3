from django.shortcuts import render, redirect
from django.contrib import messages
from .models import UserProfile

# عرض تسجيل الحساب الجديد
def register_view(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")

        # التحقق من أن البريد غير مستخدم مسبقًا
        if UserProfile.objects.filter(email=email).exists():
            messages.error(request, "هذا البريد مستخدم بالفعل.")
        else:
            UserProfile.objects.create(name=name, email=email)
            messages.success(request, "تم إنشاء الحساب بنجاح!")
            return redirect("login")

    return render(request, "accunt/register.html")

# عرض تسجيل الدخول
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        name = request.POST.get("name")

        # التحقق من وجود المستخدم
        if UserProfile.objects.filter(email=email, name=name).exists():
            messages.success(request, "تم تسجيل الدخول بنجاح!")
            return render(request, "accunt/welcome.html", {"name": name})
        else:
            messages.error(request, "بيانات الدخول غير صحيحة.")
    return render(request, "accunt/login.html")

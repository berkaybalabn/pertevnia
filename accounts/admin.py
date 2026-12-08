from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class PertevniaUserAdmin(UserAdmin):
    list_display = ("username", "email", "email_verified", "is_staff", "is_active")
    fieldsets = UserAdmin.fieldsets + (("Doğrulama", {"fields": ("email_verified",)}),)
    add_fieldsets = (
        (None, {"fields": ("username", "email", "email_verified", "password1", "password2")}),
    )

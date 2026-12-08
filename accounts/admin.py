from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class PertevniaUserAdmin(UserAdmin):
    add_fieldsets = (
        (None, {"fields": ("username", "email", "password1", "password2")}),
    )

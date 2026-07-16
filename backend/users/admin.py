from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Follow


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ["username", "email", "display_name", "is_admin_curator", "is_staff"]
    fieldsets = UserAdmin.fieldsets + (
        ("Profile", {"fields": ("display_name", "avatar", "bio", "is_admin_curator")}),
    )


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display = ["follower", "following", "created_at"]
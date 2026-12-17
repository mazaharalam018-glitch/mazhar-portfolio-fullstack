from django.contrib import admin
from .models import SiteProfile, Project, ContactMessage


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "email", "updated_at")
    fieldsets = (
        ("Identity", {"fields": ("name", "role", "headline", "bio")}),
        ("Contact", {"fields": ("email", "location")}),
        ("Profile photos", {"fields": ("hero_image", "about_image")}),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "featured", "published", "display_order", "updated_at")
    list_filter = ("featured", "published", "category")
    search_fields = ("title", "description", "category")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("display_order", "-created_at")
    fieldsets = (
        ("Project Details", {"fields": ("title", "slug", "category", "description", "cover_image")}),
        ("Links & Stack", {"fields": ("live_url", "github_url", "technologies")}),
        ("Visibility", {"fields": ("featured", "published", "display_order")}),
    )


@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)

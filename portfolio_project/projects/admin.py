from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "url", "is_featured", "order", "created_at")
    list_editable = ("is_featured", "order")
    list_filter = ("is_featured",)
    search_fields = ("name", "description", "tech_stack")
    fieldsets = (
        (None, {"fields": ("name", "url", "description", "tech_stack", "thumbnail")}),
        ("Display", {"fields": ("is_featured", "order")}),
    )

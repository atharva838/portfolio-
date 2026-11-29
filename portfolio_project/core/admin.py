from django.contrib import admin

from .models import EducationEntry, SiteProfile, Skill


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    # Singleton model: never show "Add" (there's only ever one profile) and
    # never allow delete, so the admin sidebar just goes straight to editing it.
    fieldsets = (
        ("Identity", {"fields": ("full_name", "tagline", "bio", "profile_image", "resume")}),
        ("Contact", {"fields": ("email", "phone", "location")}),
        ("Social links", {"fields": ("github_url", "linkedin_url", "twitter_url")}),
    )

    def has_add_permission(self, request):
        return not SiteProfile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "proficiency", "order")
    list_editable = ("proficiency", "order")
    ordering = ("order", "name")


@admin.register(EducationEntry)
class EducationEntryAdmin(admin.ModelAdmin):
    list_display = ("title", "institution", "score", "year", "order")
    list_editable = ("order",)
    ordering = ("order",)

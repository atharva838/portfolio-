from django.contrib import admin

from .models import Availability, MeetingRequest


@admin.register(Availability)
class AvailabilityAdmin(admin.ModelAdmin):
    list_display = ("get_day_display", "is_available", "start_time", "end_time")
    list_editable = ("is_available", "start_time", "end_time")
    ordering = ("day",)

    @admin.display(description="Day")
    def get_day_display(self, obj):
        return obj.get_day_display()

    def has_add_permission(self, request):
        # Exactly 7 rows (Mon-Sun) are seeded by a migration; editing is
        # done in place rather than by adding/removing days.
        return Availability.objects.count() < 7


@admin.register(MeetingRequest)
class MeetingRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "preferred_day_display", "preferred_time", "created_at", "is_resolved")
    list_editable = ("is_resolved",)
    list_filter = ("is_resolved", "preferred_day")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at",)

    @admin.display(description="Preferred day")
    def preferred_day_display(self, obj):
        return obj.get_preferred_day_display() if obj.preferred_day is not None else "-"

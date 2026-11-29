from django.db import models


class Availability(models.Model):
    """
    One row per day of the week saying whether you're free that day and,
    if so, your free time window. Edit these in /admin/ and the Contact /
    Fix a Meeting page updates automatically - no template changes needed.
    """

    class Day(models.IntegerChoices):
        MONDAY = 0, "Monday"
        TUESDAY = 1, "Tuesday"
        WEDNESDAY = 2, "Wednesday"
        THURSDAY = 3, "Thursday"
        FRIDAY = 4, "Friday"
        SATURDAY = 5, "Saturday"
        SUNDAY = 6, "Sunday"

    day = models.IntegerField(choices=Day.choices, unique=True)
    is_available = models.BooleanField(default=True)
    start_time = models.TimeField(blank=True, null=True)
    end_time = models.TimeField(blank=True, null=True)

    class Meta:
        ordering = ["day"]
        verbose_name_plural = "Availability"

    def __str__(self):
        label = self.get_day_display()
        if self.is_available and self.start_time and self.end_time:
            return f"{label}: {self.start_time.strftime('%I:%M %p')} - {self.end_time.strftime('%I:%M %p')}"
        return f"{label}: Not available"


class MeetingRequest(models.Model):
    """A message submitted via the Contact / Fix a Meeting form."""

    name = models.CharField(max_length=120)
    email = models.EmailField()
    preferred_day = models.IntegerField(
        choices=Availability.Day.choices, blank=True, null=True,
        help_text="Which day the visitor would like to meet.",
    )
    preferred_time = models.TimeField(blank=True, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(
        default=False, help_text="Mark as done once you've replied / met."
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.email})"

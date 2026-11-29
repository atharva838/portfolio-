from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Availability",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("day", models.IntegerField(choices=[
                    (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
                    (3, "Thursday"), (4, "Friday"), (5, "Saturday"), (6, "Sunday"),
                ], unique=True)),
                ("is_available", models.BooleanField(default=True)),
                ("start_time", models.TimeField(blank=True, null=True)),
                ("end_time", models.TimeField(blank=True, null=True)),
            ],
            options={
                "ordering": ["day"],
                "verbose_name_plural": "Availability",
            },
        ),
        migrations.CreateModel(
            name="MeetingRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("preferred_day", models.IntegerField(blank=True, choices=[
                    (0, "Monday"), (1, "Tuesday"), (2, "Wednesday"),
                    (3, "Thursday"), (4, "Friday"), (5, "Saturday"), (6, "Sunday"),
                ], help_text="Which day the visitor would like to meet.", null=True)),
                ("preferred_time", models.TimeField(blank=True, null=True)),
                ("message", models.TextField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("is_resolved", models.BooleanField(default=False, help_text="Mark as done once you've replied / met.")),
            ],
            options={
                "ordering": ["-created_at"],
            },
        ),
    ]

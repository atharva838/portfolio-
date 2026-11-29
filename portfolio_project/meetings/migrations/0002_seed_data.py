from datetime import time

from django.db import migrations


def seed_data(apps, schema_editor):
    Availability = apps.get_model("meetings", "Availability")

    # Mon(0) - Fri(4): available 7 PM - 8 PM. Sat(5)/Sun(6): not available.
    # Change any of this in /admin/ -> Availability any time.
    weekday_defaults = {0, 1, 2, 3, 4}
    for day in range(7):
        is_available = day in weekday_defaults
        Availability.objects.get_or_create(
            day=day,
            defaults=dict(
                is_available=is_available,
                start_time=time(19, 0) if is_available else None,
                end_time=time(20, 0) if is_available else None,
            ),
        )


def remove_seed_data(apps, schema_editor):
    Availability = apps.get_model("meetings", "Availability")
    Availability.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("meetings", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_seed_data),
    ]

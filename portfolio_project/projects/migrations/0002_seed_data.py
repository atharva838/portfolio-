from django.db import migrations


def seed_data(apps, schema_editor):
    Project = apps.get_model("projects", "Project")
    # Placeholder entry so the Projects page & admin aren't empty on first run.
    # Edit this (or delete it and add your real repos) from /admin/ -> Projects.
    Project.objects.get_or_create(
        name="My GitHub Projects",
        defaults=dict(
            url="https://github.com/atharva838",
            description=(
                "This is a placeholder project entry. Open the admin panel "
                "(Projects) and replace it with your real projects - name, "
                "live/GitHub URL, and a short description for each."
            ),
            tech_stack="HTML, CSS, JavaScript",
            is_featured=True,
            order=0,
        ),
    )


def remove_seed_data(apps, schema_editor):
    Project = apps.get_model("projects", "Project")
    Project.objects.filter(name="My GitHub Projects").delete()


class Migration(migrations.Migration):

    dependencies = [
        ("projects", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_seed_data),
    ]

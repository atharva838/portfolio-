from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("url", models.URLField(help_text="Live demo link or GitHub repo URL.", verbose_name="Project URL")),
                ("description", models.TextField()),
                ("thumbnail", models.ImageField(blank=True, help_text="Optional screenshot/thumbnail shown on the project card.", null=True, upload_to="projects/")),
                ("tech_stack", models.CharField(blank=True, help_text='Comma-separated, e.g. "Django, HTML, CSS, JS"', max_length=200)),
                ("is_featured", models.BooleanField(default=True, help_text="Featured projects show up first, including on the Home page.")),
                ("order", models.PositiveSmallIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={
                "ordering": ["-is_featured", "order", "-created_at"],
            },
        ),
    ]

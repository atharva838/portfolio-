from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="SiteProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(default="Atharva Dharmesh Gurav", max_length=150)),
                ("tagline", models.CharField(
                    default="Aspiring Backend Developer (Django) | Future AI/ML",
                    help_text="Short line shown under your name on the Home page.",
                    max_length=200,
                )),
                ("bio", models.TextField(blank=True, help_text="A few sentences about yourself, shown on the About page.")),
                ("profile_image", models.ImageField(blank=True, help_text="Optional photo/avatar shown on Home & About.", null=True, upload_to="profile/")),
                ("resume", models.FileField(blank=True, help_text="Optional PDF resume, linked from the Connect/About page.", null=True, upload_to="resume/")),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("phone", models.CharField(blank=True, max_length=20)),
                ("github_url", models.URLField(blank=True)),
                ("linkedin_url", models.URLField(blank=True)),
                ("twitter_url", models.URLField(blank=True, verbose_name="Twitter / X URL")),
                ("location", models.CharField(blank=True, max_length=100)),
            ],
            options={
                "verbose_name": "Site Profile",
                "verbose_name_plural": "Site Profile",
            },
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=60)),
                ("proficiency", models.PositiveSmallIntegerField(
                    default=70,
                    help_text="0-100, used to size the skill bar on the About page.",
                )),
                ("order", models.PositiveSmallIntegerField(default=0)),
            ],
            options={
                "ordering": ["order", "name"],
            },
        ),
        migrations.CreateModel(
            name="EducationEntry",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(help_text='e.g. "B.Tech - Information Technology", "Diploma in ICT", "10th Standard"', max_length=150)),
                ("institution", models.CharField(blank=True, max_length=200)),
                ("score", models.CharField(blank=True, help_text='e.g. "8.28 CGPA" or "89.90%"', max_length=50)),
                ("year", models.CharField(blank=True, help_text='e.g. "2023 - Present", "2022"', max_length=50)),
                ("order", models.PositiveSmallIntegerField(default=0, help_text="Lower numbers appear first (most recent first).")),
            ],
            options={
                "ordering": ["order"],
                "verbose_name_plural": "Education entries",
            },
        ),
    ]

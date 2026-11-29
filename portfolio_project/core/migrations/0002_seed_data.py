from django.db import migrations


def seed_data(apps, schema_editor):
    SiteProfile = apps.get_model("core", "SiteProfile")
    Skill = apps.get_model("core", "Skill")
    EducationEntry = apps.get_model("core", "EducationEntry")

    # --- everything here is editable later from /admin/ -------------------
    SiteProfile.objects.get_or_create(
        pk=1,
        defaults=dict(
            full_name="Atharva Dharmesh Gurav",
            tagline="Aspiring Backend Developer (Django) | Future AI/ML",
            bio=(
                "I'm a B.Tech Information Technology student with a focus on "
                "backend development using Django, and I'm building toward a "
                "future in AI/ML. I enjoy turning ideas into working, "
                "deployable web applications - this portfolio itself is one "
                "of them. (Edit this bio any time from the admin panel.)"
            ),
            email="guravatharva05@gmail.com",
            phone="+91 7096733203",
            github_url="https://github.com/atharva838",
            linkedin_url="https://www.linkedin.com/in/atharva-gurav-6126102a4/",
            location="India",
        ),
    )

    for name, proficiency, order in [
        ("Python", 80, 0),
        ("Django", 75, 1),
        ("HTML", 90, 2),
        ("CSS", 85, 3),
        ("JavaScript", 70, 4),
    ]:
        Skill.objects.get_or_create(
            name=name, defaults={"proficiency": proficiency, "order": order}
        )

    for title, institution, score, year, order in [
        ("B.Tech, Information Technology (2nd Year)", "RNGPIT", "", "2024 - Present", 0),
        ("Diploma in Information & Communication Technology (ICT)", "SSGP", "8.28 CGPA", "", 1),
        ("10th Standard", "", "89.90%", "", 2),
    ]:
        EducationEntry.objects.get_or_create(
            title=title,
            defaults={"institution": institution, "score": score, "year": year, "order": order},
        )


def remove_seed_data(apps, schema_editor):
    SiteProfile = apps.get_model("core", "SiteProfile")
    Skill = apps.get_model("core", "Skill")
    EducationEntry = apps.get_model("core", "EducationEntry")
    SiteProfile.objects.filter(pk=1).delete()
    Skill.objects.all().delete()
    EducationEntry.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_data, remove_seed_data),
    ]

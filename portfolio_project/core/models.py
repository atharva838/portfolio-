from django.core.exceptions import ValidationError
from django.db import models


class SiteProfile(models.Model):
    """
    Holds all the "about me" / contact-card content shown across the site
    (Home, About, Connect). Deliberately kept as a singleton: there's only
    ever one row, editable from the admin, so you never touch templates
    again to update your name, bio, links, phone, etc.
    """

    full_name = models.CharField(max_length=150, default="Atharva Dharmesh Gurav")
    tagline = models.CharField(
        max_length=200,
        default="Aspiring Backend Developer (Django) | Future AI/ML",
        help_text="Short line shown under your name on the Home page.",
    )
    bio = models.TextField(
        blank=True,
        help_text="A few sentences about yourself, shown on the About page.",
    )
    profile_image = models.ImageField(
        upload_to="profile/", blank=True, null=True,
        help_text="Optional photo/avatar shown on Home & About.",
    )
    resume = models.FileField(
        upload_to="resume/", blank=True, null=True,
        help_text="Optional PDF resume, linked from the Connect/About page.",
    )

    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True, verbose_name="Twitter / X URL")
    location = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = "Site Profile"
        verbose_name_plural = "Site Profile"

    def __str__(self):
        return self.full_name

    def clean(self):
        # Enforce a single row (pk=1) so the whole site always has exactly
        # one profile to render, instead of needing extra "which one" logic.
        if not self.pk and SiteProfile.objects.exists():
            raise ValidationError(
                "A Site Profile already exists - edit the existing one "
                "instead of creating a new one."
            )

    def save(self, *args, **kwargs):
        self.pk = 1
        self.full_clean()
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class Skill(models.Model):
    name = models.CharField(max_length=60)
    proficiency = models.PositiveSmallIntegerField(
        default=70,
        help_text="0-100, used to size the skill bar on the About page.",
    )
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class EducationEntry(models.Model):
    title = models.CharField(
        max_length=150,
        help_text='e.g. "B.Tech - Information Technology", "Diploma in ICT", "10th Standard"',
    )
    institution = models.CharField(max_length=200, blank=True)
    score = models.CharField(
        max_length=50, blank=True,
        help_text='e.g. "8.28 CGPA" or "89.90%"',
    )
    year = models.CharField(
        max_length=50, blank=True,
        help_text='e.g. "2026 - Present", "2023-2026"', "2022-2023" ,
    )
    order = models.PositiveSmallIntegerField(
        default=0, help_text="Lower numbers appear first (most recent first)."
    )

    class Meta:
        ordering = ["order"]
        verbose_name_plural = "Education entries"

    def __str__(self):
        return self.title

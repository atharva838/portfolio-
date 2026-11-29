from django.db import models


class Project(models.Model):
    """
    A single portfolio project. Fully manageable from /admin/ — add new
    projects or edit existing ones there and they show up on the site
    immediately, no code or redeploy needed.
    """

    name = models.CharField(max_length=120)
    url = models.URLField("Project URL", help_text="Live demo link or GitHub repo URL.")
    description = models.TextField()
    thumbnail = models.ImageField(
        upload_to="projects/", blank=True, null=True,
        help_text="Optional screenshot/thumbnail shown on the project card.",
    )
    tech_stack = models.CharField(
        max_length=200, blank=True,
        help_text='Comma-separated, e.g. "Django, HTML, CSS, JS"',
    )
    is_featured = models.BooleanField(
        default=True,
        help_text="Featured projects show up first, including on the Home page.",
    )
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_featured", "order", "-created_at"]

    def __str__(self):
        return self.name

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]

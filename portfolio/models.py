from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=80)
    summary = models.CharField(max_length=255)
    problem = models.TextField(blank=True)
    tools = models.CharField(max_length=255, blank=True)
    features = models.TextField(blank=True, help_text="One feature per line.")
    contribution = models.TextField(blank=True)
    challenge = models.TextField(blank=True)
    lesson = models.TextField(blank=True)
    visual_steps = models.CharField(max_length=255, blank=True, help_text="Separate steps with |.")
    image_path = models.CharField(max_length=255, blank=True, help_text="Path relative to a static directory.")
    image_alt = models.CharField(max_length=255, blank=True)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title

    @property
    def detail_sections(self):
        return [
            ("Business problem", self.problem), ("Tools used", self.tools),
            ("Key features", self.features), ("My contribution", self.contribution),
            ("Biggest challenge", self.challenge), ("What I learned", self.lesson),
        ]

    @property
    def steps(self):
        return self.visual_steps.split("|") if self.visual_steps else []

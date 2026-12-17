from django.db import models
from django.utils.text import slugify


class SiteProfile(models.Model):
    name = models.CharField(max_length=120, default="Mazhar Alam")
    role = models.CharField(max_length=160, default="Full Stack Developer")
    headline = models.CharField(max_length=220, blank=True, default="Building thoughtful digital experiences.")
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=160, blank=True, default="Lucknow, India · Remote friendly")
    hero_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    about_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site profile"
        verbose_name_plural = "Site profile"

    def __str__(self):
        return f"{self.name} — Portfolio profile"


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(unique=True, blank=True)
    category = models.CharField(max_length=120, blank=True)
    description = models.TextField()
    cover_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    technologies = models.JSONField(default=list, blank=True)
    featured = models.BooleanField(default=False)
    published = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    class Meta:
        ordering = ["display_order", "-created_at"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.subject or 'Contact'}"

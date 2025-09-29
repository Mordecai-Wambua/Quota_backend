from django.conf import settings
from django.db import models
from django.utils.text import slugify
import uuid

class Article(models.Model):
    title = models.CharField(max_length=255)
    description = models.CharField(max_length=255, default="No description")
    slug = models.SlugField(max_length=255, unique=True, blank=True, editable=False)
    content = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # link to your CustomUser
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # this points to CustomUser
        on_delete=models.CASCADE,
        related_name="articles"
    )
    category = models.CharField(max_length=255, blank=True)
    featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            unique_suffix = uuid.uuid4().hex[:8]
            self.slug = f"{base_slug}-{unique_suffix}"
        super().save(*args, **kwargs)


from django.db import models
from pgvector.django import VectorField


class Article(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()

    embedding = VectorField(
        dimensions=384,
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



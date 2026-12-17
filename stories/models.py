from django.db import models

class Story(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    content = models.TextField()
    slug = models.SlugField(unique=True)
    cover = models.ImageField(
        upload_to='covers/',
        blank=True
    )

    def __str__(self):
        return self.title
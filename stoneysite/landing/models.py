from django.db import models


class JobPhoto(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    caption = models.CharField(max_length=140)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(
        upload_to='job_photos/%Y/%m/%d/'
    )
    public = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['-created']
        indexes = [
            models.Index(fields=['-created']),
        ]

    def __str__(self):
        return self.title
    

class Service(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name
    


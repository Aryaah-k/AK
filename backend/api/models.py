from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} <{self.email}>"

class Skill(models.Model):
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50, default="Core")
    proficiency = models.IntegerField(default=90)
    icon = models.CharField(max_length=50, blank=True, default="")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    tags = models.CharField(max_length=200, help_text="Comma-separated tags", default="React, Next.js, Django")
    link = models.URLField(blank=True, default="")
    github = models.URLField(blank=True, default="")
    image = models.URLField(blank=True, default="")
    featured = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

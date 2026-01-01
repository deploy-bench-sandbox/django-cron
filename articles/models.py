from django.db import models


class Article(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    published_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title


class JobRun(models.Model):
    name = models.CharField(max_length=100)
    ran_at = models.DateTimeField(auto_now_add=True)
    detail = models.CharField(max_length=300, blank=True)

    class Meta:
        ordering = ["-ran_at"]

    def __str__(self):
        return f"{self.name} at {self.ran_at.isoformat()}"


class HealthProbe(models.Model):
    nonce = models.CharField(max_length=64, primary_key=True)
    created_at = models.DateTimeField(auto_now=True)

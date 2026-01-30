from django.db import models

# Create your models here.

class GitHubIssue(models.Model):
    repo = models.CharField(max_length=255)
    issue_id = models.IntegerField()
    title = models.TextField()
    body = models.TextField(null=True, blank=True)
    html_url = models.URLField()
    created_at = models.DateTimeField()

    class Meta:
        unique_together = ('repo', 'issue_id')

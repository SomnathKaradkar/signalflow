from django.db import models

class OperationalSignal(models.Model):
    raw_text = models.TextField()
    category = models.CharField(max_length=50)
    domain = models.CharField(max_length=50)
    severity = models.CharField(max_length=20)
    keywords = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.raw_text[:50]

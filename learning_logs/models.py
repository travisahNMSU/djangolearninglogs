from django.db import models
from django.contrib.auth.models import User

class Topic(models.Model):
    """Defines a topic of interest with the current date/time."""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        """Formats the output as a String.
        
        Returns: A String of the Topic's name"""
        return self.text

class Entry(models.Model):
    """Defines an entry about a topic with the current date/time."""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Formats the output as a String of the first 50 characters.
        
        Returns: A String of the start of the entry, trailing off into
        ellipsis after the 50th character"""
        return f"{self.text[:50]}..."
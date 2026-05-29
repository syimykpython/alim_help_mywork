
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_library.settings')

from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    grade = models.IntegerField()
    subject = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def str(self):
        return self.title

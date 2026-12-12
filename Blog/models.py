from django.db import models
from django.conf import settings
# Create your models here



class Post(models.Model):
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts',
    )
    title = models.CharField(max_length=100)
    text = models.TextField()
    date_of_creation = models.DateField()


    def __str__(self):
        return self.title
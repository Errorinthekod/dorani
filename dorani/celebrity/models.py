from django.db import models

# Create your models here.

class Celebrity(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    state = models.CharField(max_length=200)
    profession = models.CharField(max_length=200)
    photo = models.ImageField(upload_to="media/celebrity")
    bio = models.TextField()

    def __str__(self):
        return self.name

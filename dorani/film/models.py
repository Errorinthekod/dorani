from django.db import models
from datetime import datetime

from django.db.models.fields import CharField

# Create your models here.


class Genre(models.Model):
   name = models.CharField(max_length=100, null = False, blank = False)
   description = models.TextField()

def __str__(self):
    return self.name, self.country

class Film(models.Model):
    name = models.CharField(max_length=200)
    # celebrity_id = models.ForeignKey('Celebrity')
    genre_id = models.ForeignKey('Genre', on_delete=models.CASCADE)
    # comment_id =  models.ForeignKey('Comment')
    producer = models.CharField(max_length=200)
    description = models.TextField()
    country = models.CharField(max_length=50)
    poster = models.ImageField(upload_to="static/media/posters")
    rating = models.DecimalField(decimal_places=1, max_digits=2)
    video = models.FileField(upload_to="static/media/trailers")
    image = models.ImageField(upload_to="static/media/images")
    seasons = models.IntegerField()
    episodes = models.IntegerField()
    release = models.DateTimeField(default=datetime.now())
    age_rating = models.IntegerField(default=14)
    duration = models.IntegerField()
    fact = models.TextField()

def __str__(self):
    return self.name, self.country


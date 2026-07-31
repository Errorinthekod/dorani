from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class User(AbstractUser):
    pass

class Profile(models.Model):
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length= 100)
    last_name = models.CharField(max_length= 100)
    photo = models.ImageField(upload_to='static/media/profile_images')
    country = models.CharField(max_length=200)
    state = models.CharField(max_length=200)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
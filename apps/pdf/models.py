from django.db import models

# Create your models here.


class Profile(models.Model):

    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=50)
    summary = models.TextField(max_length=500)
    previous_work = models.TextField(max_length=500)
    school = models.CharField(max_length=500)
    university = models.CharField(max_length=500)
    skills = models.TextField(max_length=100)


    def __str__(self):
        return self.name

  
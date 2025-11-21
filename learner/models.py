from django.db import models

class learner(models.Model):
    firstname = models.CharField(max_length=225)
    lastname = models.CharField(max_length=225)
# Create your models here.

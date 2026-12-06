from django.db import models

# Create your models here.
class Contacts(models.Model):
    firstname = models.CharField(max_length = 255)
    lastname = models.CharField(max_length = 255)
    email = models.CharField(max_length = 255)
    number = models.IntegerField(default=0) 

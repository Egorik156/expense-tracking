from django.db import models

# Create your models here.
class Data(models.Model):
    Name = models.TextField()
    Description = models.TextField()
    Photo = models.ImageField()


class name_pas(models.Model):
    name = models.TextField(unique=True)
    password = models.TextField()

class Business(models.Model):
    name = models.TextField()
    name_bus = models.TextField(default="NULL")
    summa = models.FloatField()
    change = models.FloatField()
    data = models.DateField()
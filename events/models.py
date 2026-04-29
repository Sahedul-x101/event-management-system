from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=30)
    description = models.TextField()


class Event(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Participant(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    events = models.ManyToManyField(Event)



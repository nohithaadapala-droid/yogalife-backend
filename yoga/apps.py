from django.db import models


class YogaExercise(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    description = models.TextField()
    benefits = models.TextField()
    duration = models.IntegerField()
    difficulty = models.CharField(max_length=50)

    def __str__(self):
        return self.name
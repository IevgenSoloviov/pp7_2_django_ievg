from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=120)
    director = models.CharField(max_length=120)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.title} ({self.year})"


class Actor(models.Model):
    name = models.CharField(max_length=120)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name="actors")

    def __str__(self):
        return self.name

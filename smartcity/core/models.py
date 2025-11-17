from django.db import models

class City(models.Model):
    name = models.CharField(max_length=100)
    # URL-friendly naam (jaise "new-delhi" ya "mumbai")
    slug = models.SlugField(unique=True) 

    # Map ko center karne ke liye
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.name
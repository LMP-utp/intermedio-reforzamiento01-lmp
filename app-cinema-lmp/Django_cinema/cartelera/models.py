from django.db import models

# Create your models here.
class Pelicula (models.Model):
    titulo = models.CharField(max_length=150)
    genero = models.CharField(max_length=50)
    duracion = models.PositiveBigIntegerField(unique=True)
    clasificacion = models.CharField(max_length=20)
    

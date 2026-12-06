from django.db import models

# Create your models here.
class Pelicula (models.Model):
    titulo = models.CharField(max_length=150)
    genero = models.CharField(max_length=50)
    duracion = models.PositiveIntegerField()
    clasificacion = models.CharField(max_length=20)
    def __str__(self):
        return self.titulo


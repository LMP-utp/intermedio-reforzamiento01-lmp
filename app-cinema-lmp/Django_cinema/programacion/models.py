from django.db import models
from cartelera.models import Pelicula

# Create your models here.
class Sala (models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()
    def __str__(self):
            return self.nombre

class Funcion (models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha_hora = models.DateTimeField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    estado = models.CharField(max_length=20)
    def __str__(self):
            return f"{self.fecha_hora} - {self.pelicula.titulo} - Sala: {self.sala.nombre}"
    


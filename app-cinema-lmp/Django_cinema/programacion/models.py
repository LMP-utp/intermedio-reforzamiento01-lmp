from django.db import models
from .models import Pelicula
from .models import Sala

# Create your models here.
class Sala (models.Model):
    nombre = models.CharField(50)
    capacidad = models.PositiveBigIntegerField(unique=True)

class Funcion (models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha_hora = models.DateTimeField()
    precio = models.DecimalField(8,2)
    estado = models.CharField(20)


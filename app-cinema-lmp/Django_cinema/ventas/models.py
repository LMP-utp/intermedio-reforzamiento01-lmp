from django.db import models
from .models import Funcion
from .models import Entrada

# Create your models here.
class Entrada (models.Model):
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    asiento = models.CharField(10)
    vendido = models.BooleanField(default=False)

class SnackCompra (models.Model):
    entrada = models.ForeignKey(Entrada, on_delete=models.CASCADE)
    producto = models.CharField(10)
    cantidad = models.PositiveIntegerField(unique=True)
    precio_unitario = models.DecimalField(8,2)
    
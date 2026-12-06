from django.contrib import admin
from .models import Entrada, SnackCompra

# Register your models here.
admin.site.register([Entrada, SnackCompra])

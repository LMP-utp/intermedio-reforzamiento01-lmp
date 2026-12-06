from django.contrib import admin
from .models import Sala, Funcion

# Register your models here.
admin.site.register([Sala, Funcion])
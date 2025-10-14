from django.db import models
# Create your models here.

class Vela(models.Model):
    nombre = models.CharField(max_length=100)
    aroma = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    imagen = models.ImageField(upload_to='velas/', blank=True, null=True)

class Difusor(models.Model):
    nombre = models.CharField(max_length=100)
    duracion_horas = models.IntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    imagen = models.ImageField(upload_to='difusor', blank=True, null=True)

class HomeSpray(models.Model):
    nombre = models.CharField(max_length=100)
    volumen_ml = models.IntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)
    imagen = models.ImageField(upload_to='homesprays/', blank=True, null=True)

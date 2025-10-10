from django.db import models
# Create your models here.

class Vela(models.Model):
    nombre = models.CharField(max_length=100)
    aroma = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} - Aroma: {self.aroma} - Precio: ${self.precio}"

class Difusor(models.Model):
    nombre = models.CharField(max_length=100)
    duracion_horas = models.IntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} - Duración: {self.duracion_horas} hs - Precio: ${self.precio}"

class HomeSpray(models.Model):
    nombre = models.CharField(max_length=100)
    volumen_ml = models.IntegerField()
    precio = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} - Volumen: {self.volumen_ml} ml - Precio: ${self.precio}"
    

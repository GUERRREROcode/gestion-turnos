from django.db import models
from django.contrib.auth.models import User

class Aula(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()

    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    aula = models.ForeignKey(Aula, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()

    ESTADOS = [
        ('activo', 'Activo'),
        ('cancelado', 'Cancelado'),
    ]
    estado = models.CharField(max_length=20, choices=ESTADOS, default='activo')

    def __str__(self):
        return f"{self.aula} - {self.fecha} ({self.hora_inicio}-{self.hora_fin})"
class Mensaje(models.Model):
    titulo = models.CharField(max_length=150)
    cuerpo = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

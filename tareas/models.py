from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class usuario(AbstractUser):
    nombre_completos = models.CharField(max_length=200)
    correo = models.EmailField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.BooleanField(default=True)
    ROLES = (
        ('ADMIN', 'Administrador'),
        ('USER', 'Usuario'),
    )
    rol = models.CharField(max_length=10, choices=ROLES, default='USER')

    def __str__(self):
        return self.nombre_completos
    
class tarea(models.Model):
    PRIORIDAD_CHOICES = (
        ('ALTA', 'Alta'),
        ('MEDIA', 'Media'),
        ('BAJA', 'Baja'),
    )
    ESTADO_CHOICES = (
        ('Asignado', 'Asignado'),
        ('En proceso', 'En Proceso'),
        ('Completo', 'Completada'),
    )
    nombre = models.CharField(max_length=100)
    fecha_vencimiento = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='Asignado')
    usuario_asignado = models.ForeignKey(usuario, on_delete=models.CASCADE)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.usuario_asignado}"
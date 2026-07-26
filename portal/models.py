from django.contrib.auth.models import User
from django.db import models


class Area(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = "Área"
        verbose_name_plural = "Áreas"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class PerfilUsuario(models.Model):
    usuario = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="perfil",
    )

    area = models.ForeignKey(
        Area,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="usuarios",
    )

    def __str__(self):
        return f"{self.usuario.username} - {self.area or 'Sin área'}"


class Programa(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    version = models.CharField(max_length=50, blank=True)

    archivo = models.FileField(
        upload_to="programas/"
    )

    areas = models.ManyToManyField(
        Area,
        related_name="programas",
    )

    activo = models.BooleanField(default=True)
    fecha_subida = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Programa"
        verbose_name_plural = "Programas"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre
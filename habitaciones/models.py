
from django.db import models


class Habitacion(models.Model):

    ESTADOS_HABITACION = [
        ('Disponible', 'Disponible'),
        ('Ocupada', 'Ocupada'),
        ('Limpieza', 'Limpieza'),
        ('Mantenimiento', 'Mantenimiento'),
    ]

    numero = models.CharField(
        max_length=10,
        default='000'
    )

    tipo = models.CharField(
        max_length=50
    )

    acomodacion = models.CharField(
        max_length=50,
        default='Sin definir'
    )

    capacidad_pax = models.IntegerField(
        default=1
    )

    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS_HABITACION,
        default='Disponible'
    )

    def __str__(self):
        return f"{self.numero} - {self.tipo}"

    class Meta:
        verbose_name = "Habitación"
        verbose_name_plural = "Habitaciones"


class MantenimientoHabitacion(models.Model):

    habitacion = models.ForeignKey(
        Habitacion,
        on_delete=models.CASCADE
    )

    fecha_inicio = models.DateField()

    fecha_fin = models.DateField()

    motivo = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Mantenimiento Hab. {self.habitacion.numero}"

    class Meta:
        verbose_name = "Mantenimiento"
        verbose_name_plural = "Mantenimientos"

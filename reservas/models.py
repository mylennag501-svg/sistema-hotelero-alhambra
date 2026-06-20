from django.db import models
from clientes.models import Cliente
from habitaciones.models import Habitacion


class Reserva(models.Model):

    ESTADOS_RESERVA = [
        ('Reservado', 'Reservado'),
        ('Check-In', 'Check-In'),
        ('Check-Out', 'Check-Out'),
        ('Cancelado', 'Cancelado'),
        ('No Show', 'No Show'),
    ]

    METODOS_PAGO = [
        ('Efectivo', 'Efectivo'),
        ('Consignacion', 'Consignacion'),
        ('Transferencia', 'Transferencia'),
    ]

    check_in = models.DateField()

    check_out = models.DateField()

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS_RESERVA,
        default='Reservado'
    )

    no_pax = models.IntegerField()

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    habitacion = models.ForeignKey(
        Habitacion,
        on_delete=models.CASCADE
    )

    valor_reserva = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    abono = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    metodo_pago = models.CharField(
        max_length=20,
        choices=METODOS_PAGO,
        blank=True,
        null=True
    )

    comprobante_pago = models.ImageField(
        upload_to='comprobantes/',
        blank=True,
        null=True
    )

    observaciones = models.TextField(
        blank=True,
        null=True
    )

    solicitud_habitacion = models.TextField(
        blank=True,
        null=True
    )

    @property
    def saldo(self):
        return self.valor_reserva - self.abono

    def __str__(self):
        return f"Reserva {self.id}"
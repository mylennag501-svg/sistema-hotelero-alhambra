from django.shortcuts import render

from habitaciones.models import Habitacion
from clientes.models import Cliente
from reservas.models import Reserva


def inicio(request):

    total_habitaciones = Habitacion.objects.count()

    disponibles = Habitacion.objects.filter(
        estado='Disponible'
    ).count()

    ocupadas = Habitacion.objects.filter(
        estado='Ocupada'
    ).count()

    limpieza = Habitacion.objects.filter(
        estado='Limpieza'
    ).count()

    mantenimiento = Habitacion.objects.filter(
        estado='Mantenimiento'
    ).count()

    total_clientes = Cliente.objects.count()

    total_reservas = Reserva.objects.count()

    ultimas = Reserva.objects.order_by(
        '-id'
    )[:5]

    return render(
        request,
        'dashboard/inicio.html',
        {
            'total_habitaciones': total_habitaciones,
            'disponibles': disponibles,
            'ocupadas': ocupadas,
            'limpieza': limpieza,
            'mantenimiento': mantenimiento,
            'total_clientes': total_clientes,
            'total_reservas': total_reservas,
            'ultimas': ultimas,
        }
    )
# Create your views here.

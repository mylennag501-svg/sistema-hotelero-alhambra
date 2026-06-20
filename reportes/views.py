from django.shortcuts import render
from habitaciones.models import Habitacion
from reservas.models import Reserva


def reporte_ocupacion(request):

    total = Habitacion.objects.count()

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

    porcentaje = 0

    if total > 0:
        porcentaje = round(
            (ocupadas / total) * 100,
            2
        )

    return render(
        request,
        'reportes/ocupacion.html',
        {
            'total': total,
            'disponibles': disponibles,
            'ocupadas': ocupadas,
            'limpieza': limpieza,
            'mantenimiento': mantenimiento,
            'porcentaje': porcentaje,
        }
    )

from reservas.models import Reserva


def reporte_ventas(request):

    reservas = Reserva.objects.filter(
        estado='Check-Out'
    )

    total_ventas = 0

    for reserva in reservas:

        dias = (
            reserva.check_out -
            reserva.check_in
        ).days

        valor = (
            dias *
            reserva.habitacion.precio
        )

        total_ventas += valor

    return render(
        request,
        'reportes/ventas.html',
        {
            'reservas': reservas,
            'total_ventas': total_ventas,
        }
    )

from habitaciones.models import Habitacion


def reporte_camareria(request):

    habitaciones_limpieza = Habitacion.objects.filter(
        estado='Limpieza'
    )

    return render(
        request,
        'reportes/camareria.html',
        {
            'habitaciones': habitaciones_limpieza
        }
    )
def cuadro_ocupacion(request):

    habitaciones = Habitacion.objects.all()

    return render(
        request,
        'reportes/cuadro_ocupacion.html',
        {
            'habitaciones': habitaciones
        }
    )

def reporte_ventas(request):

    reservas = Reserva.objects.all()

    total_ventas = 0

    for reserva in reservas:

        dias = (
            reserva.check_out -
            reserva.check_in
        ).days

        valor = (
            dias *
            reserva.habitacion.precio
        )

        total_ventas += valor

    return render(
        request,
        'reportes/ventas.html',
        {
            'reservas': reservas,
            'total_ventas': total_ventas
        }
    )
# Create your views here.

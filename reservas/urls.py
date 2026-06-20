from django.urls import path

from .views import (
    lista_reservas,
    crear_reserva,
    editar_reserva,
    eliminar_reserva,
    checkin_reserva,
    checkout_reserva,
    disponibilidad,
    detalle_reserva,
)

urlpatterns = [

    path(
        '',
        lista_reservas,
        name='lista_reservas'
    ),

    path(
        'crear/',
        crear_reserva,
        name='crear_reserva'
    ),

    path(
        'editar/<int:id>/',
        editar_reserva,
        name='editar_reserva'
    ),

    path(
        'eliminar/<int:id>/',
        eliminar_reserva,
        name='eliminar_reserva'
    ),

    path(
    'checkin/<int:id>/',
    checkin_reserva,
    name='checkin_reserva'
),

path(
    'checkout/<int:id>/',
    checkout_reserva,
    name='checkout_reserva'
),

path(
    'disponibilidad/',
    disponibilidad,
    name='disponibilidad'
),

path(
    'detalle/<int:id>/',
    detalle_reserva,
    name='detalle_reserva'
),
]

from django.urls import path

from .views import (
    lista_habitaciones,
    crear_habitacion,
    editar_habitacion,
    eliminar_habitacion,
    mapa_habitaciones
)

urlpatterns = [

    path(
        '',
        lista_habitaciones,
        name='lista_habitaciones'
    ),

    path(
        'crear/',
        crear_habitacion,
        name='crear_habitacion'
    ),

    path(
        'editar/<int:id>/',
        editar_habitacion,
        name='editar_habitacion'
    ),

    path(
        'eliminar/<int:id>/',
        eliminar_habitacion,
        name='eliminar_habitacion'
    ),
    path(
    'mapa/',
    mapa_habitaciones,
    name='mapa_habitaciones'
),
]
from django.urls import path

from .views import (
    reporte_ocupacion,
    reporte_ventas,
    reporte_camareria,
    cuadro_ocupacion
)

urlpatterns = [

    path(
        'ocupacion/',
        reporte_ocupacion,
        name='reporte_ocupacion'
    ),

    path(
        'ventas/',
        reporte_ventas,
        name='reporte_ventas'
    ),

    path(
        'camareria/',
        reporte_camareria,
        name='reporte_camareria'
    ),

    path(
        'cuadro/',
        cuadro_ocupacion,
        name='cuadro_ocupacion'
    ),
]
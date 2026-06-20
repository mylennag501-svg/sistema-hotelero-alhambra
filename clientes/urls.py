from django.urls import path
from .views import (
    lista_clientes,
    crear_cliente,
    editar_cliente,
    eliminar_cliente
)

urlpatterns = [
    path('', lista_clientes, name='lista_clientes'),
    path('crear/', crear_cliente, name='crear_cliente'),
    path(
        'editar/<int:id>/',
        editar_cliente,
        name='editar_cliente'
    ),
    path(
    'eliminar/<int:id>/',
    eliminar_cliente,
    name='eliminar_cliente'
),
]
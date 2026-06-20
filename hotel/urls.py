from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [


path(
    '',
    include('dashboard.urls')
),

path(
    'admin/',
    admin.site.urls
),

path(
    'login/',
    include('usuarios.urls')
),

path(
    'habitaciones/',
    include('habitaciones.urls')
),

path(
    'clientes/',
    include('clientes.urls')
),

path(
    'reservas/',
    include('reservas.urls')
),

path(
    'reportes/',
    include('reportes.urls')
),

]

urlpatterns += static(
settings.MEDIA_URL,
document_root=settings.MEDIA_ROOT
)

from datetime import date
import calendar

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Habitacion, MantenimientoHabitacion
from .forms import HabitacionForm
from reservas.models import Reserva


@login_required
def lista_habitaciones(request):
    habitaciones = Habitacion.objects.all().order_by('numero')

    return render(
        request,
        'habitaciones/lista.html',
        {'habitaciones': habitaciones}
    )


@login_required
def crear_habitacion(request):
    if request.method == 'POST':
        form = HabitacionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('lista_habitaciones')
    else:
        form = HabitacionForm()

    return render(
        request,
        'habitaciones/crear.html',
        {'form': form}
    )


@login_required
def editar_habitacion(request, id):
    habitacion = get_object_or_404(Habitacion, id=id)

    if request.method == 'POST':
        form = HabitacionForm(request.POST, instance=habitacion)

        if form.is_valid():
            form.save()
            return redirect('lista_habitaciones')
    else:
        form = HabitacionForm(instance=habitacion)

    return render(
        request,
        'habitaciones/editar.html',
        {'form': form}
    )


@login_required
def eliminar_habitacion(request, id):
    habitacion = get_object_or_404(Habitacion, id=id)
    habitacion.delete()

    return redirect('lista_habitaciones')


@login_required
def mapa_habitaciones(request):
    hoy = date.today()

    mes = int(request.GET.get('mes', hoy.month))
    anio = int(request.GET.get('anio', hoy.year))

    primer_dia = date(anio, mes, 1)
    ultimo_dia_num = calendar.monthrange(anio, mes)[1]
    ultimo_dia = date(anio, mes, ultimo_dia_num)

    dias = []
    for numero_dia in range(1, ultimo_dia_num + 1):
        dias.append(date(anio, mes, numero_dia))

    habitaciones = Habitacion.objects.all().order_by('numero')

    reservas = Reserva.objects.filter(
        check_in__lte=ultimo_dia,
        check_out__gt=primer_dia
    )

    mantenimientos = MantenimientoHabitacion.objects.filter(
        fecha_inicio__lte=ultimo_dia,
        fecha_fin__gte=primer_dia
    )

    calendario = []

    for habitacion in habitaciones:
        fila = {
            'habitacion': habitacion,
            'dias': []
        }

        for dia in dias:
            clase = 'dia-libre'
            texto = ''
            reserva_id = None

            reserva_dia = reservas.filter(
                habitacion=habitacion,
                check_in__lte=dia,
                check_out__gt=dia
            ).first()

            if reserva_dia:
                texto = reserva_dia.cliente.nombre
                reserva_id = reserva_dia.id

                if reserva_dia.estado == 'Reservado':
                    clase = 'dia-reservado'

                elif reserva_dia.estado == 'Check-In':
                    clase = 'dia-checkin'

                elif reserva_dia.estado == 'Cancelado':
                    clase = 'dia-cancelado'

                else:
                    clase = 'dia-reservado'

            else:
                salida_limpieza = Reserva.objects.filter(
                    habitacion=habitacion,
                    check_out=dia,
                    estado='Check-Out'
                ).first()

                if salida_limpieza:
                    clase = 'dia-limpieza'
                    texto = 'Limpieza'

                mantenimiento_dia = mantenimientos.filter(
                    habitacion=habitacion,
                    fecha_inicio__lte=dia,
                    fecha_fin__gte=dia
                ).first()

                if mantenimiento_dia:
                    clase = 'dia-mantenimiento'
                    texto = 'Mtto'

            fila['dias'].append({
                'fecha': dia,
                'clase': clase,
                'texto': texto,
                'reserva_id': reserva_id
            })

        calendario.append(fila)

    mes_anterior = mes - 1
    anio_anterior = anio

    if mes_anterior == 0:
        mes_anterior = 12
        anio_anterior -= 1

    mes_siguiente = mes + 1
    anio_siguiente = anio

    if mes_siguiente == 13:
        mes_siguiente = 1
        anio_siguiente += 1

    meses = [
        {'numero': 1, 'nombre': 'Enero'},
        {'numero': 2, 'nombre': 'Febrero'},
        {'numero': 3, 'nombre': 'Marzo'},
        {'numero': 4, 'nombre': 'Abril'},
        {'numero': 5, 'nombre': 'Mayo'},
        {'numero': 6, 'nombre': 'Junio'},
        {'numero': 7, 'nombre': 'Julio'},
        {'numero': 8, 'nombre': 'Agosto'},
        {'numero': 9, 'nombre': 'Septiembre'},
        {'numero': 10, 'nombre': 'Octubre'},
        {'numero': 11, 'nombre': 'Noviembre'},
        {'numero': 12, 'nombre': 'Diciembre'},
    ]

    return render(
        request,
        'habitaciones/mapa.html',
        {
            'calendario': calendario,
            'dias': dias,
            'mes': mes,
            'anio': anio,
            'meses': meses,
            'mes_anterior': mes_anterior,
            'anio_anterior': anio_anterior,
            'mes_siguiente': mes_siguiente,
            'anio_siguiente': anio_siguiente,
        }
    )
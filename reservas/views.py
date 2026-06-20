from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Reserva
from .forms import ReservaForm
from habitaciones.models import Habitacion


@login_required
def lista_reservas(request):
    reservas = Reserva.objects.all().order_by('-id')

    return render(
        request,
        'reservas/lista.html',
        {
            'reservas': reservas
        }
    )


@login_required
def crear_reserva(request):
    if request.method == 'POST':

        form = ReservaForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            reserva = form.save()

            if reserva.estado == 'Check-In':
                reserva.habitacion.estado = 'Ocupada'
                reserva.habitacion.save()

            return redirect('lista_reservas')

    else:
        datos = {}

        habitacion = request.GET.get('habitacion')
        check_in = request.GET.get('check_in')
        check_out = request.GET.get('check_out')

        if habitacion:
            datos['habitacion'] = habitacion

        if check_in:
            datos['check_in'] = check_in

        if check_out:
            datos['check_out'] = check_out

        form = ReservaForm(initial=datos)

    return render(
        request,
        'reservas/crear.html',
        {
            'form': form
        }
    )


@login_required
def editar_reserva(request, id):
    reserva = get_object_or_404(
        Reserva,
        id=id
    )

    if request.method == 'POST':

        form = ReservaForm(
            request.POST,
            request.FILES,
            instance=reserva
        )

        if form.is_valid():
            reserva = form.save()

            if reserva.estado == 'Check-In':
                reserva.habitacion.estado = 'Ocupada'
                reserva.habitacion.save()

            elif reserva.estado == 'Check-Out':
                reserva.habitacion.estado = 'Limpieza'
                reserva.habitacion.save()

            elif reserva.estado in ['Cancelado', 'No Show']:
                reserva.habitacion.estado = 'Disponible'
                reserva.habitacion.save()

            return redirect('lista_reservas')

    else:
        form = ReservaForm(instance=reserva)

    return render(
        request,
        'reservas/editar.html',
        {
            'form': form,
            'reserva': reserva
        }
    )


@login_required
def eliminar_reserva(request, id):
    reserva = get_object_or_404(
        Reserva,
        id=id
    )

    reserva.habitacion.estado = 'Disponible'
    reserva.habitacion.save()

    reserva.delete()

    return redirect('lista_reservas')


@login_required
def checkin_reserva(request, id):
    reserva = get_object_or_404(
        Reserva,
        id=id
    )

    reserva.estado = 'Check-In'
    reserva.save()

    reserva.habitacion.estado = 'Ocupada'
    reserva.habitacion.save()

    return redirect('lista_reservas')


@login_required
def checkout_reserva(request, id):
    reserva = get_object_or_404(
        Reserva,
        id=id
    )

    reserva.estado = 'Check-Out'
    reserva.save()

    reserva.habitacion.estado = 'Limpieza'
    reserva.habitacion.save()

    return redirect('lista_reservas')


@login_required
def disponibilidad(request):
    habitaciones = Habitacion.objects.filter(
        estado='Disponible'
    )

    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    pax = request.GET.get('pax')

    if pax:
        habitaciones = habitaciones.filter(
            capacidad_pax__gte=pax
        )

    if check_in and check_out:
        ocupadas = Reserva.objects.filter(
            check_in__lt=check_out,
            check_out__gt=check_in,
            estado__in=[
                'Reservado',
                'Check-In'
            ]
        ).values_list(
            'habitacion_id',
            flat=True
        )

        habitaciones = habitaciones.exclude(
            id__in=ocupadas
        )

    return render(
        request,
        'reservas/disponibilidad.html',
        {
            'habitaciones': habitaciones,
            'check_in': check_in,
            'check_out': check_out,
            'pax': pax,
        }
    )
@login_required
def detalle_reserva(request, id):

    reserva = get_object_or_404(
        Reserva,
        id=id
    )

    return render(
        request,
        'reservas/detalle.html',
        {
            'reserva': reserva
        }
    )
from django import forms
from .models import Reserva
from habitaciones.models import Habitacion


class ReservaForm(forms.ModelForm):

    class Meta:
        model = Reserva

        fields = [
            'cliente',
            'habitacion',
            'check_in',
            'check_out',
            'estado',
            'no_pax',
            'valor_reserva',
            'abono',
            'metodo_pago',
            'comprobante_pago',
            'observaciones',
            'solicitud_habitacion',
        ]

        widgets = {
            'cliente': forms.Select(attrs={'class': 'form-select'}),
            'habitacion': forms.Select(attrs={'class': 'form-select'}),
            'check_in': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'check_out': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'no_pax': forms.NumberInput(attrs={'class': 'form-control'}),
            'valor_reserva': forms.NumberInput(attrs={'class': 'form-control'}),
            'abono': forms.NumberInput(attrs={'class': 'form-control'}),
            'metodo_pago': forms.Select(attrs={'class': 'form-select'}),
            'comprobante_pago': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'observaciones': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'solicitud_habitacion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Toallas extra, cama adicional, decoración, almohadas, etc.'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.instance.pk:
            self.fields['habitacion'].queryset = Habitacion.objects.filter(
                estado='Disponible'
            )
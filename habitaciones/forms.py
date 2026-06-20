from django import forms
from .models import Habitacion


class HabitacionForm(forms.ModelForm):

    class Meta:
        model = Habitacion
        fields = '__all__'

        widgets = {

            'numero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Número de habitación'
                }
            ),

            'tipo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ej: Sencilla, Doble, Suite'
                }
            ),

            'acomodacion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ej: Cama sencilla, Cama doble, King'
                }
            ),

            'capacidad_pax': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Capacidad de personas'
                }
            ),

            'precio': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Precio por noche'
                }
            ),

            'estado': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

        }
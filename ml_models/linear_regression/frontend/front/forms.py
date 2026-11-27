from django import forms


class AreaForm(forms.Form):
    area = forms.FloatField(
        label='Área del terreno',
        min_value=1,
        max_value=100000,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Ej: 80',
            'step': 'any',
            'min': '1',
            'inputmode': 'decimal',
        }),
        error_messages={
            'required': 'Ingresa el área del terreno.',
            'invalid': 'Escribe solo números, por ejemplo 80.',
            'min_value': 'El área debe ser de al menos 1 m².',
            'max_value': 'El área no puede superar 100.000 m².',
        },
    )

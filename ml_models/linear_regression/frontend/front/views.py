from django.shortcuts import render

from .forms import AreaForm
from .services import BackendError, pedir_precio


def index(request):
    contexto = {'precio': None, 'por_m2': None, 'mensaje': None}

    if request.method == 'POST':
        form = AreaForm(request.POST)
        if form.is_valid():
            area = form.cleaned_data['area']
            try:
                precio = pedir_precio(area)
            except BackendError:
                contexto['mensaje'] = (
                    'No se pudo calcular el precio. '
                    'Verifica que el servidor esté activo e inténtalo de nuevo.'
                )
            else:
                if precio <= 0:
                    # Una regresión lineal puede dar valores negativos
                    # fuera del rango de los datos de entrenamiento.
                    contexto['mensaje'] = (
                        'Para esa área el modelo no entrega una estimación válida. '
                        'Prueba con un área mayor.'
                    )
                else:
                    contexto['precio'] = precio
                    contexto['por_m2'] = precio / area
                    contexto['area'] = area
    else:
        form = AreaForm()

    contexto['form'] = form
    return render(request, 'front/index.html', contexto)

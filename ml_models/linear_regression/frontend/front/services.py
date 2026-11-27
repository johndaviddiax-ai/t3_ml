"""Comunicación con la API de FastAPI."""
import requests
from django.conf import settings


class BackendError(Exception):
    """La API no respondió o devolvió una respuesta inesperada."""


def pedir_precio(area_m2):
    """Envía el área a POST /predict y devuelve el precio estimado en COP."""
    try:
        respuesta = requests.post(
            settings.BACKEND_URL,
            json={'terreno_m2': area_m2},
            timeout=settings.BACKEND_TIMEOUT,
        )
        respuesta.raise_for_status()
        return float(respuesta.json()['precio_estimado_cop'])
    except (requests.RequestException, KeyError, TypeError, ValueError) as error:
        raise BackendError(str(error)) from error

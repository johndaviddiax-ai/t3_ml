from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from .services import BackendError


class IndexTests(TestCase):
    def test_carga_la_pagina(self):
        respuesta = self.client.get(reverse('index'))
        self.assertContains(respuesta, 'Estimador de precio de terrenos')
        self.assertContains(respuesta, '3494620')

    @patch('front.views.pedir_precio', return_value=754555555.5)
    def test_muestra_precio_en_cop(self, _):
        respuesta = self.client.post(reverse('index'), {'area': '80'})
        self.assertContains(respuesta, '$ 754.555.556 COP')

    def test_rechaza_area_invalida(self):
        respuesta = self.client.post(reverse('index'), {'area': '-5'})
        self.assertContains(respuesta, 'al menos 1 m²')

    @patch('front.views.pedir_precio', return_value=-100.0)
    def test_precio_negativo_no_se_muestra(self, _):
        respuesta = self.client.post(reverse('index'), {'area': '20'})
        self.assertContains(respuesta, 'no entrega una estimación válida')

    @patch('front.views.pedir_precio', side_effect=BackendError('caído'))
    def test_backend_caido(self, _):
        respuesta = self.client.post(reverse('index'), {'area': '80'})
        self.assertContains(respuesta, 'No se pudo calcular')

"""Pruebas de valores límite, clases inválidas y API."""

import pytest

from app import app
from prestamo import validar_monto


@pytest.mark.parametrize(
    "monto, esperado",
    [
        (4999, False),
        (5000, True),
        (5001, True),
        (99999, True),
        (100000, True),
        (100001, False),
    ],
)
def test_valores_limite(monto, esperado):
    assert validar_monto(monto)[0] is esperado


@pytest.mark.parametrize("monto", [None, "5000", True, float("nan"), float("inf")])
def test_datos_invalidos(monto):
    assert validar_monto(monto)[0] is False


def test_api_acepta_monto_valido():
    respuesta = app.test_client().post("/api/prestamos/validar", json={"monto": 15000})
    assert respuesta.status_code == 200
    assert respuesta.get_json()["valido"] is True


def test_api_rechaza_peticion_sin_json():
    respuesta = app.test_client().post("/api/prestamos/validar", data="hola")
    assert respuesta.status_code == 400


def test_pagina_y_salud():
    cliente = app.test_client()
    assert cliente.get("/").status_code == 200
    assert cliente.get("/salud").get_json() == {"estado": "ok"}

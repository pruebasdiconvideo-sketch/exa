"""Reglas de negocio para la solicitud de un préstamo."""

import math

MONTO_MINIMO = 5000
MONTO_MAXIMO = 100000


def validar_monto(monto):
    """Devuelve (es_valido, mensaje) para un monto en soles."""
    if isinstance(monto, bool) or not isinstance(monto, (int, float)):
        return False, "Ingrese un número, por ejemplo 15000."
    if isinstance(monto, float) and not math.isfinite(monto):
        return False, "Ingrese un número, por ejemplo 15000."
    if monto < MONTO_MINIMO:
        return False, "El monto mínimo es S/ 5000."
    if monto > MONTO_MAXIMO:
        return False, "El monto máximo es S/ 100000."
    return True, "Monto válido."

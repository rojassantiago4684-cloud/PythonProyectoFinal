"""Funciones públicas del paquete de facturación de energía."""

from .consejos import generarConsejos
from .estratos import AJUSTES_POR_ESTRATO, obtenerAjusteEstrato
from .medidor import calcularConsumo
from .recibo import crearRecibo, formatearRecibo, guardarRecibo
from .tarifas import CARGO_FIJO_COP, VALOR_KWH_COP, calcularValores

__all__ = [
    "AJUSTES_POR_ESTRATO",
    "CARGO_FIJO_COP",
    "VALOR_KWH_COP",
    "calcularConsumo",
    "calcularValores",
    "crearRecibo",
    "formatearRecibo",
    "generarConsejos",
    "guardarRecibo",
    "obtenerAjusteEstrato",
]


if __name__ == "__main__":
    print("Paquete energia disponible.")

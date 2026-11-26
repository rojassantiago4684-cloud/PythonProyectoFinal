"""Funciones públicas del paquete de facturación de energía."""

from .consejos import generar_consejos
from .estratos import AJUSTES_POR_ESTRATO, obtener_ajuste_estrato
from .medidor import calcular_consumo
from .recibo import crear_recibo, formatear_recibo, guardar_recibo
from .tarifas import CARGO_FIJO_COP, VALOR_KWH_COP, calcular_valores

__all__ = [
    "AJUSTES_POR_ESTRATO",
    "CARGO_FIJO_COP",
    "VALOR_KWH_COP",
    "calcular_consumo",
    "calcular_valores",
    "crear_recibo",
    "formatear_recibo",
    "generar_consejos",
    "guardar_recibo",
    "obtener_ajuste_estrato",
]


if __name__ == "__main__":
    print("Paquete energia disponible.")

"""Cálculo de valores de la factura con tarifas didácticas en pesos colombianos."""

import math

from .estratos import obtener_ajuste_estrato

VALOR_KWH_COP = 1000
CARGO_FIJO_COP = 10000


def calcular_valores(consumo_kwh: float, estrato: int) -> dict[str, float]:
    """Calcula el costo del consumo, el ajuste, el cargo fijo y el total."""
    if not math.isfinite(consumo_kwh) or consumo_kwh < 0:
        raise ValueError("El consumo debe ser un número finito no negativo.")

    valor_consumo = round(consumo_kwh * VALOR_KWH_COP)
    porcentaje_ajuste = obtener_ajuste_estrato(estrato)
    ajuste = round(valor_consumo * porcentaje_ajuste)
    total = valor_consumo + ajuste + CARGO_FIJO_COP

    return {
        "valor_consumo": valor_consumo,
        "ajuste": ajuste,
        "cargo_fijo": CARGO_FIJO_COP,
        "total": total,
    }


if __name__ == "__main__":
    print(calcular_valores(100, 4))

"""Cálculo de valores de la factura con tarifas didácticas en pesos colombianos."""

import math

if __package__:
    from .estratos import obtenerAjusteEstrato
else:
    from estratos import obtenerAjusteEstrato

VALOR_KWH_COP = 1000
CARGO_FIJO_COP = 10000


def calcularValores(consumoKwh, estrato):
    """Calcula el costo del consumo, el ajuste, el cargo fijo y el total."""
    if not math.isfinite(consumoKwh) or consumoKwh < 0:
        raise ValueError("El consumo debe ser un número finito no negativo.")

    valorConsumo = round(consumoKwh * VALOR_KWH_COP)
    porcentajeAjuste = obtenerAjusteEstrato(estrato)
    ajuste = round(valorConsumo * porcentajeAjuste)
    total = valorConsumo + ajuste + CARGO_FIJO_COP

    return {
        "valorConsumo": valorConsumo,
        "ajuste": ajuste,
        "cargoFijo": CARGO_FIJO_COP,
        "total": total,
    }


if __name__ == "__main__":
    print(calcularValores(100, 4))

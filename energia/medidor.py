"""Validación de lecturas y cálculo del consumo del medidor."""

import math


def calcularConsumo(lecturaAnterior, lecturaActual):
    """Valida las lecturas y devuelve el consumo en kWh."""
    for nombre, lectura in (
        ("lectura anterior", lecturaAnterior),
        ("lectura actual", lecturaActual),
    ):
        if isinstance(lectura, bool) or not isinstance(lectura, (int, float)):
            raise ValueError(f"La {nombre} debe ser un número.")
        if not math.isfinite(lectura) or lectura < 0:
            raise ValueError(f"La {nombre} debe ser un número finito no negativo.")

    if lecturaActual < lecturaAnterior:
        raise ValueError("La lectura actual no puede ser menor que la lectura anterior.")

    return lecturaActual - lecturaAnterior


if __name__ == "__main__":
    print(calcularConsumo(1250, 1385))

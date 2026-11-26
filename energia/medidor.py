"""Validación de lecturas y cálculo del consumo del medidor."""

import math


def calcular_consumo(lectura_anterior: float, lectura_actual: float) -> float:
    """Valida las lecturas y devuelve el consumo en kWh."""
    for nombre, lectura in (
        ("lectura anterior", lectura_anterior),
        ("lectura actual", lectura_actual),
    ):
        if isinstance(lectura, bool) or not isinstance(lectura, (int, float)):
            raise ValueError(f"La {nombre} debe ser un número.")
        if not math.isfinite(lectura) or lectura < 0:
            raise ValueError(f"La {nombre} debe ser un número finito no negativo.")

    if lectura_actual < lectura_anterior:
        raise ValueError("La lectura actual no puede ser menor que la lectura anterior.")

    return lectura_actual - lectura_anterior


if __name__ == "__main__":
    print(calcular_consumo(1250, 1385))

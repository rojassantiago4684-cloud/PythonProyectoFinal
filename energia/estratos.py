"""Tabla de ajustes por estrato definida para este proyecto."""

AJUSTES_POR_ESTRATO = {
    1: (1, -0.50),
    2: (2, -0.40),
    3: (3, -0.15),
    4: (4, 0.00),
    5: (5, 0.20),
    6: (6, 0.20),
}


def obtener_ajuste_estrato(estrato: int) -> float:
    """Devuelve el ajuste asociado al estrato, como proporción."""
    if isinstance(estrato, bool) or not isinstance(estrato, int):
        raise ValueError("El estrato debe ser un número entero entre 1 y 6.")

    if estrato not in AJUSTES_POR_ESTRATO:
        raise ValueError("El estrato debe estar entre 1 y 6.")

    return AJUSTES_POR_ESTRATO[estrato][1]


if __name__ == "__main__":
    for estrato, (_, ajuste) in AJUSTES_POR_ESTRATO.items():
        print(f"Estrato {estrato}: {ajuste:+.0%}")

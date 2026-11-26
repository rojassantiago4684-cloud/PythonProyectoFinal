"""Recomendaciones de ahorro según el consumo mensual."""


def generar_consejos(consumo_kwh: float) -> list[str]:
    """Devuelve recomendaciones para el nivel de consumo indicado."""
    if consumo_kwh < 0:
        raise ValueError("El consumo no puede ser negativo.")

    if consumo_kwh <= 100:
        return [
            "Tu consumo está en un nivel bajo; mantén estos buenos hábitos.",
            "Apaga las luces y desconecta los equipos que no estés usando.",
        ]

    if consumo_kwh <= 250:
        return [
            "Tu consumo está en un nivel moderado; revisa los equipos de mayor uso.",
            "Usa bombillos LED y aprovecha la luz natural.",
            "Evita dejar cargadores y electrodomésticos conectados sin necesidad.",
        ]

    return [
        "Tu consumo está alto; revisa si hay equipos encendidos por mucho tiempo.",
        "Reduce el uso de calentadores y otros aparatos de alto consumo.",
        "Verifica el estado de la nevera y evita abrirla innecesariamente.",
    ]


if __name__ == "__main__":
    for consejo in generar_consejos(300):
        print(consejo)

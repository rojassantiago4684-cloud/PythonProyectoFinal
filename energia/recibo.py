"""Emisión de facturas y almacenamiento del historial en CSV."""

import csv
from datetime import datetime
from pathlib import Path
from typing import TypedDict


class Recibo(TypedDict):
    """Datos de una factura de energía."""

    fecha: str
    contrato: str
    lectura_anterior: float
    lectura_actual: float
    consumo_kwh: float
    estrato: int
    valor_consumo: float
    ajuste: float
    cargo_fijo: float
    total: float
    consejos: list[str]


CAMPOS_CSV = (
    "fecha",
    "contrato",
    "lectura_anterior",
    "lectura_actual",
    "consumo_kwh",
    "estrato",
    "valor_consumo",
    "ajuste",
    "cargo_fijo",
    "total",
    "consejos",
)


def crear_recibo(
    contrato: str,
    lectura_anterior: float,
    lectura_actual: float,
    consumo_kwh: float,
    estrato: int,
    valores: dict[str, float],
    consejos: list[str],
) -> Recibo:
    """Reúne los datos del consumo en un registro de factura."""
    return {
        "fecha": datetime.now().astimezone().isoformat(timespec="seconds"),
        "contrato": contrato,
        "lectura_anterior": lectura_anterior,
        "lectura_actual": lectura_actual,
        "consumo_kwh": consumo_kwh,
        "estrato": estrato,
        "valor_consumo": valores["valor_consumo"],
        "ajuste": valores["ajuste"],
        "cargo_fijo": valores["cargo_fijo"],
        "total": valores["total"],
        "consejos": consejos,
    }


def formatear_recibo(recibo: Recibo) -> str:
    """Devuelve la factura como texto listo para mostrar."""
    ajuste = recibo["ajuste"]
    signo_ajuste = "+" if ajuste >= 0 else "-"
    recomendaciones = "\n".join(
        f"- {consejo}" for consejo in recibo["consejos"]
    )

    return (
        "FACTURA DE ENERGÍA\n"
        f"Fecha: {recibo['fecha']}\n"
        f"Contrato: {recibo['contrato']}\n"
        f"Estrato: {recibo['estrato']}\n"
        f"Lectura anterior: {recibo['lectura_anterior']:,.1f} kWh\n"
        f"Lectura actual: {recibo['lectura_actual']:,.1f} kWh\n"
        f"Consumo: {recibo['consumo_kwh']:,.1f} kWh\n"
        f"Valor del consumo: ${recibo['valor_consumo']:,.0f} COP\n"
        f"Ajuste por estrato: {signo_ajuste} ${abs(ajuste):,.0f} COP\n"
        f"Cargo fijo: ${recibo['cargo_fijo']:,.0f} COP\n"
        f"TOTAL A PAGAR: ${recibo['total']:,.0f} COP\n\n"
        f"Consejos de ahorro:\n{recomendaciones}"
    )


def guardar_recibo(recibo: Recibo, ruta_archivo: Path | None = None) -> Path:
    """Agrega la factura al CSV y devuelve la ruta del archivo."""
    if ruta_archivo is None:
        ruta_archivo = (
            Path(__file__).resolve().parent.parent
            / "datos"
            / "historial_facturas.csv"
        )

    ruta_archivo.parent.mkdir(parents=True, exist_ok=True)
    escribir_encabezado = (
        not ruta_archivo.exists() or ruta_archivo.stat().st_size == 0
    )

    with ruta_archivo.open("a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        if escribir_encabezado:
            escritor.writerow(CAMPOS_CSV)
        escritor.writerow(
            [
                recibo["fecha"],
                recibo["contrato"],
                recibo["lectura_anterior"],
                recibo["lectura_actual"],
                recibo["consumo_kwh"],
                recibo["estrato"],
                recibo["valor_consumo"],
                recibo["ajuste"],
                recibo["cargo_fijo"],
                recibo["total"],
                " | ".join(recibo["consejos"]),
            ]
        )

    return ruta_archivo


if __name__ == "__main__":
    print("Módulo de recibos listo para crear y guardar facturas.")

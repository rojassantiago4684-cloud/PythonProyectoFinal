"""Crea facturas y guarda su historial en datos/historial_facturas.csv."""

import csv
from datetime import datetime
from pathlib import Path

CAMPOS_CSV = (
    "fecha",
    "contrato",
    "lecturaAnterior",
    "lecturaActual",
    "consumoKwh",
    "estrato",
    "valorConsumo",
    "ajuste",
    "cargoFijo",
    "total",
    "consejos",
)


def crearRecibo(
    contrato,
    lecturaAnterior,
    lecturaActual,
    consumoKwh,
    estrato,
    valores,
    consejos,
):
    """Reúne la información necesaria para mostrar y guardar una factura."""
    return {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "contrato": contrato,
        "lecturaAnterior": lecturaAnterior,
        "lecturaActual": lecturaActual,
        "consumoKwh": consumoKwh,
        "estrato": estrato,
        "valorConsumo": valores["valorConsumo"],
        "ajuste": valores["ajuste"],
        "cargoFijo": valores["cargoFijo"],
        "total": valores["total"],
        "consejos": consejos,
    }


def formatearRecibo(recibo):
    """Devuelve los datos de la factura como texto."""
    if recibo["ajuste"] < 0:
        textoAjuste = f"Subsidio: ${abs(recibo['ajuste']):,.0f} COP"
    elif recibo["ajuste"] > 0:
        textoAjuste = f"Contribución: ${recibo['ajuste']:,.0f} COP"
    else:
        textoAjuste = "Ajuste por estrato: $0 COP"

    textoConsejos = ""
    for consejo in recibo["consejos"]:
        textoConsejos += f"- {consejo}\n"

    texto = (
        "FACTURA DE ENERGÍA\n"
        f"Fecha: {recibo['fecha']}\n"
        f"Contrato: {recibo['contrato']}\n"
        f"Estrato: {recibo['estrato']}\n"
        f"Lectura anterior: {recibo['lecturaAnterior']} kWh\n"
        f"Lectura actual: {recibo['lecturaActual']} kWh\n"
        f"Consumo: {recibo['consumoKwh']} kWh\n"
        f"Valor del consumo: ${recibo['valorConsumo']:,.0f} COP\n"
        f"{textoAjuste}\n"
        f"Cargo fijo: ${recibo['cargoFijo']:,.0f} COP\n"
        f"TOTAL A PAGAR: ${recibo['total']:,.0f} COP\n\n"
        f"Consejos de ahorro:\n{textoConsejos}"
    )
    return texto


def guardarRecibo(recibo):
    """Agrega una factura al archivo CSV ubicado en la carpeta datos."""
    rutaArchivo = (
        Path(__file__).resolve().parent.parent
        / "datos"
        / "historial_facturas.csv"
    )

    rutaArchivo.parent.mkdir(exist_ok=True)
    escribirEncabezado = (
        not rutaArchivo.exists() or rutaArchivo.stat().st_size == 0
    )

    with rutaArchivo.open("a", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        if escribirEncabezado:
            escritor.writerow(CAMPOS_CSV)

        escritor.writerow(
            [
                recibo["fecha"],
                recibo["contrato"],
                recibo["lecturaAnterior"],
                recibo["lecturaActual"],
                recibo["consumoKwh"],
                recibo["estrato"],
                recibo["valorConsumo"],
                recibo["ajuste"],
                recibo["cargoFijo"],
                recibo["total"],
                " | ".join(recibo["consejos"]),
            ]
        )

    return rutaArchivo


if __name__ == "__main__":
    print("Las facturas se guardarán en datos/historial_facturas.csv.")

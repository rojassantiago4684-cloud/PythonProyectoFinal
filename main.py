"""Interfaz para calcular y mostrar una factura de energía."""

import energia
import streamlit


if __name__ == "__main__":
    streamlit.set_page_config(
        page_title="Factura de energía",
        page_icon="⚡",
    )
    streamlit.title("Simulador de consumo eléctrico")
    streamlit.write(
        "Valores del proyecto: $1.000 COP por kWh y cargo fijo de "
        "$10.000 COP. El ajuste por estrato se aplica al consumo."
    )

    contrato = streamlit.text_input("Número de contrato")
    lecturaAnterior = streamlit.number_input(
        "Lectura anterior (kWh)",
        min_value=0.0,
        step=1.0,
    )
    lecturaActual = streamlit.number_input(
        "Lectura actual (kWh)",
        min_value=lecturaAnterior,
        step=1.0,
    )
    estrato = streamlit.selectbox(
        "Estrato socioeconómico",
        [1, 2, 3, 4, 5, 6],
    )

    if streamlit.button("Calcular factura"):
        if contrato.strip() == "":
            streamlit.error("Escribe el número de contrato.")
        else:
            consumoKwh = energia.calcularConsumo(
                lecturaAnterior,
                lecturaActual,
            )
            valores = energia.calcularValores(consumoKwh, estrato)
            consejos = energia.generarConsejos(consumoKwh)
            recibo = energia.crearRecibo(
                contrato,
                lecturaAnterior,
                lecturaActual,
                consumoKwh,
                estrato,
                valores,
                consejos,
            )

            streamlit.subheader("Factura")
            streamlit.text(energia.formatearRecibo(recibo))

            rutaArchivo = energia.guardarRecibo(recibo)
            streamlit.success(f"Factura guardada en: {rutaArchivo}")

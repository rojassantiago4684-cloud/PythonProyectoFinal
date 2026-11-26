"""Interfaz gráfica para simular y emitir una factura de energía."""

import streamlit as st

from energia import (
    calcular_consumo,
    calcular_valores,
    crear_recibo,
    formatear_recibo,
    generar_consejos,
    guardar_recibo,
)


def main() -> None:
    """Muestra el formulario y presenta la factura calculada."""
    st.set_page_config(page_title="Factura de energía", page_icon="⚡")
    st.title("Simulador de consumo eléctrico")
    st.caption(
        "Valores didácticos del proyecto: $1.000 COP/kWh y cargo fijo de "
        "$10.000 COP. El ajuste por estrato se aplica al consumo."
    )

    with st.form("formulario_factura"):
        contrato = st.text_input("Número de contrato")
        lectura_anterior = st.number_input(
            "Lectura anterior (kWh)", min_value=0.0, step=1.0
        )
        lectura_actual = st.number_input(
            "Lectura actual (kWh)", min_value=0.0, step=1.0
        )
        estrato = st.selectbox("Estrato socioeconómico", [1, 2, 3, 4, 5, 6])
        enviar = st.form_submit_button("Calcular factura")

    if not enviar:
        return

    if not contrato.strip():
        st.error("Escribe el número de contrato.")
        return

    try:
        consumo = calcular_consumo(lectura_anterior, lectura_actual)
        valores = calcular_valores(consumo, estrato)
        consejos = generar_consejos(consumo)
        recibo = crear_recibo(
            contrato,
            lectura_anterior,
            lectura_actual,
            consumo,
            estrato,
            valores,
            consejos,
        )
    except ValueError as error:
        st.error(str(error))
        return

    st.subheader("Factura")
    st.text(formatear_recibo(recibo))

    try:
        ruta = guardar_recibo(recibo)
    except OSError as error:
        st.error(f"No se pudo guardar el recibo: {error}")
    else:
        st.success(f"Factura guardada en: {ruta}")


if __name__ == "__main__":
    main()
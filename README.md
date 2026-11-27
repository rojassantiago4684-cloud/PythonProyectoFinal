# Proyecto Final - Aplicación 10

Simulador didáctico de facturas de consumo eléctrico.

## Estructura del proyecto

```text
proyecto_final10/
├── main.py
├── datos/
│   └── historial_facturas.csv  (se crea al guardar una factura)
├── requirements.txt
└── energia/
    ├── __init__.py
    ├── estratos.py
    ├── medidor.py
    ├── tarifas.py
    ├── consejos.py
    └── recibo.py
```

## Esquema general de la guía del profesor

Los nombres `modulo_1.py` a `modulo_5.py` describen responsabilidades
genéricas; debajo se indica qué archivo de `energia/` cumple cada una.

```text
proyecto_final/
├── main.py ## Interfaz gráfica y captura de datos del usuario
├── datos/ ## Carpeta donde se guardan recibos o registros
└── nombre_paquete/
    ├── __init__.py ## Fachada que reexporta funciones y constantes
    ├── modulo_1.py ## Catálogo: diccionarios y tuplas
    ├── modulo_2.py ## Reglas de negocio, validaciones y ciclos
    ├── modulo_3.py ## Cálculos y tarifas con math
    ├── modulo_4.py ## Fechas y recomendaciones con datetime
    └── modulo_5.py ## Persistencia en archivos TXT o CSV
```

## Relación de cada archivo con la guía

En la guía aparecen nombres genéricos como `modulo_1.py`. En este proyecto
se usan los nombres específicos pedidos para la aplicación de energía:

## `main.py`

Muestra la interfaz hecha con Streamlit, captura los datos y llama a las
funciones de `energia`. Cumple el papel de punto de entrada y no contiene
el catálogo ni las fórmulas de facturación.

## `datos/historial_facturas.csv`

Guarda una fila por factura. Es el archivo de persistencia solicitado; se
genera cuando se calcula y guarda una factura.

## `energia/__init__.py`

Es la fachada del paquete. Reexporta las funciones y constantes para que
`main.py` pueda usarlas desde `energia`.

## `energia/estratos.py` — catálogo (`modulo_1.py`)

Contiene el diccionario `AJUSTES_POR_ESTRATO`. Cada valor es una tupla con
el número del estrato y su porcentaje de ajuste. Así se cumplen los requisitos
de diccionarios y tuplas.

## `energia/medidor.py` — reglas y validación (`modulo_2.py`)

Valida las lecturas y calcula el consumo. Usa un ciclo `for` para revisar
ambas lecturas y el módulo `math` para comprobar que sean valores finitos.

## `energia/tarifas.py` — cálculo matemático (`modulo_3.py`)

Calcula el costo del consumo, el ajuste por estrato, el cargo fijo y el total.
Usa fórmulas aritméticas y `round()` para redondear los valores; también usa
`math.isfinite()` para validar el consumo.

## `energia/consejos.py` — recomendaciones (`modulo_4.py`)

Devuelve una lista de recomendaciones según el consumo. Los distintos
umbrales seleccionan qué consejos se muestran.

## `energia/recibo.py` — factura, fecha y persistencia (`modulo_4.py` y `modulo_5.py`)

Arma y formatea la factura, añade la fecha con `datetime` y recorre la lista
de consejos con un ciclo `for`. También escribe el historial en CSV dentro de
`datos/` y usa `pathlib` para construir la ruta.

## Otros requisitos

- **Listas y ciclos:** `consejos.py` crea listas; `medidor.py` y `recibo.py`
  recorren datos con ciclos `for`.
- **Módulos nativos:** `math` se usa para validar valores; `datetime` para la
  fecha de la factura; `pathlib` para la ruta del CSV. No se necesita `random`
  porque la guía permite usar `random` o `pathlib`.
- **Docstrings y ejecución de módulos:** los módulos y funciones públicas
  incluyen docstrings. Los módulos tienen un bloque
  `if __name__ == "__main__":` para probarlos desde la consola.
- **Persistencia:** `recibo.py` guarda las facturas en
  `datos/historial_facturas.csv`.

Los valores de ejemplo son $1.000 COP por kWh y un cargo fijo de $10.000 COP.
Los porcentajes por estrato y estos valores son decisiones didácticas del
proyecto, no tarifas regulatorias verificadas.



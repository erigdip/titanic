# Análisis Visual de Supervivencia del Titanic

Este proyecto realiza un análisis de datos del famoso conjunto de datos del Titanic, generando una serie de visualizaciones interactivas para explorar las estadísticas de los pasajeros y las tasas de supervivencia. La aplicación está desarrollada en Python y utiliza las librerías `Polars` para la manipulación de datos y `Bokeh` para la creación de los gráficos.

## Gráficos Generados

El análisis visual se compone de los siguientes gráficos:

1.  **Supervivencia General**: Un gráfico de pastel que muestra la proporción de sobrevivientes y fallecidos.
2.  **Distribución de Edades**: Un histograma que muestra la distribución de las edades de los pasajeros.
3.  **Pasajeros por Clase**: Un gráfico de barras que cuenta el número de pasajeros en cada clase (1ª, 2ª, 3ª).
4.  **Supervivencia por Clase (Agrupado)**: Un gráfico de barras agrupadas que compara el número de fallecidos y sobrevivientes dentro de cada clase.
5.  **Supervivencia por Clase (Apilado)**: Un gráfico de barras apiladas que muestra la composición de fallecidos y sobrevivientes por clase.

## Como Empezar

Pasos para configurar y ejecutar el proyecto en tu máquina local.

### Prerrequisitos

-   Python 3.8 o superior.
-   Git.

### Instalación

1.  **Clona el repositorio:**
    ```sh
    git clone https://github.com/erigdip/titanic.git
    ```

2.  **Navega al directorio del proyecto:**
    ```sh
    cd titanic
    ```

3.  **Crea y activa un entorno virtual:**
    -   En Windows (PowerShell):
        ```sh
        python -m venv venv
        .\venv\Scripts\Activate.ps1
        ```
    -   En macOS/Linux:
        ```sh
        python3 -m venv venv
        source venv/bin/activate
        ```

4.  **Instala las dependencias:**
    ```sh
    pip install -r requirements.txt
    ```

### Ejecución

Una vez instaladas las dependencias, ejecuta la aplicación principal con el siguiente comando:

```sh
python -m main
```

Esto procesará los datos y generará un archivo `titanic_dashboard.html` en la raíz del proyecto, el cual puedes abrir en tu navegador para ver todas las visualizaciones.

## Estructura del Proyecto

```
.
├── data
│   └── titanic.csv
├── src
│   ├── controller
│   │   └── controller.py
│   ├── models
│   │   └── models.py
│   └── views
│       └── views.py
├── main.py
├── requirements.txt
└── dashboard_titanic.html (Generado)
```

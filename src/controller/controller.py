from bokeh.layouts import gridplot
from bokeh.io import output_file, show

# Importamos módulos propios
from src.models.models import TitanicModel
from src.views.views import PieChart, HistogramChart, BarChart, GroupedBarChart, StackedBarChart

class MainController:
    def __init__(self):
        # Ruta al archivo CSV (ajusta si está en otra carpeta, e.g., 'data/titanic.csv')
        self.model = TitanicModel("data/titanic.csv")
        self.charts = []

    def run(self):
        print("Cargando y procesando datos...")
        self.model.load_data()
        self.model.clean_data()

        # --- Obtención de datos del modelo ---
        survival_data = self.model.get_survival_stats()
        age_data = self.model.get_age_data()
        class_data = self.model.get_class_counts()
        detailed_class_data = self.model.get_survival_by_class()

        # --- Instanciación de Vistas (Polimorfismo en acción) ---
        # Creamos objetos gráficos. Note cómo todos siguen la estructura BaseChart
        chart_objects = [
            (PieChart("Porcentaje Fallecidos vs Sobrevivientes"), survival_data),
            (HistogramChart("Distribución de Edades"), age_data),
            (BarChart("Pasajeros por Clase"), class_data),
            (GroupedBarChart("Sobrevivientes/Fallecidos por Clase"), detailed_class_data),
            (StackedBarChart("Acumulado por Clase"), detailed_class_data)
        ]

        plots = []
        for chart_class, data in chart_objects:
            # Llamada polimórfica: .render() actúa distinto según la clase
            plots.append(chart_class.render(data))

        # --- Generar Layout Final ---
        # Organizamos en una cuadrícula (grid)
        layout = gridplot([
            [plots[0], plots[1]],  # Fila 1
            [plots[2], plots[3]],  # Fila 2
            [plots[4], None]       # Fila 3
        ])

        # Salida
        output_file("dashboard_titanic.html")
        print("Generando reporte en dashboard_titanic.html...")
        show(layout)
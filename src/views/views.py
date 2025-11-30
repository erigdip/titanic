from abc import ABC, abstractmethod
from math import pi
import numpy as np
import polars as pl
from bokeh.plotting import figure
from bokeh.palettes import Category10, Spectral6
from bokeh.transform import cumsum, dodge
from bokeh.models import ColumnDataSource, LabelSet

# --- Clase base para gráficos ---
class BaseChart(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def render(self, data):
        """Método polimórfico que cada hijo implementará a su manera."""
        pass

# --- Gráfico 1: Sectores (Pie Chart) ---
class PieChart(BaseChart):
    def render(self, data):
        # Data espera ser un DataFrame de Polars con cols ["Survived", "len"]
        # Convertimos a pandas temporalmente o calculamos ángulos manualmente para Bokeh
        pdf = data.to_pandas()
        
        # Mapeo para etiquetas
        pdf['Label'] = pdf['Survived'].map({0: 'Fallecidos', 1: 'Sobrevivientes'})
        pdf['angle'] = pdf['len'] / pdf['len'].sum() * 2 * pi
        pdf['color'] = ['#FF6F61', '#6B5B95']

        p = figure(height=350, title=self.title, toolbar_location=None,
                   tools="hover", tooltips="@Label: @len", x_range=(-0.5, 1.0))

        p.wedge(x=0, y=1, radius=0.4,
                start_angle=cumsum('angle', include_zero=True), end_angle=cumsum('angle'),
                line_color="white", fill_color='color', legend_field='Label', source=pdf)
        
        p.axis.axis_label = None
        p.axis.visible = False
        p.grid.grid_line_color = None
        return p

# --- Gráfico 2: Histograma ---
class HistogramChart(BaseChart):
    def render(self, data):
        # Data es una Serie de Polars (Edades)
        hist, edges = np.histogram(data.to_list(), bins=20)

        # Preparamos los datos para el ColumnDataSource, incluyendo el centro de las barras para las etiquetas
        source_data = {
            'top': hist,
            'bottom': np.zeros_like(hist),
            'left': edges[:-1],
            'right': edges[1:],
            'x_center': (edges[:-1] + edges[1:]) / 2,
            'label': hist.astype(str)
        }
        source = ColumnDataSource(data=source_data)

        p = figure(title=self.title, height=350, x_axis_label='Edad', y_axis_label='Frecuencia')
        p.quad(top='top', bottom='bottom', left='left', right='right', source=source,
               fill_color="skyblue", line_color="white")

        labels = LabelSet(x='x_center', y='top', text='label', level='glyph', y_offset=5, source=source, text_align='center', text_font_size="8pt")
        p.add_layout(labels)
        return p

# --- Gráfico 3: Barras Simples (Clase) ---
class BarChart(BaseChart):
    def render(self, data):
        # Data: Pclass, len
        source = ColumnDataSource(data.to_pandas())
        classes = source.data['Pclass']

        p = figure(x_range=classes, height=350, title=self.title,
                   x_axis_label="Clase", y_axis_label="Pasajeros")
        p.vbar(x='Pclass', top='len', width=0.5, source=source, color="#88B04B")

        # Añadimos las etiquetas numéricas sobre las barras
        labels = LabelSet(x='Pclass', y='len', text='len', level='glyph',
                          x_offset=0, y_offset=5, source=source,
                          text_align='center', text_font_size="8pt")
        p.add_layout(labels)

        return p

# --- Gráfico 4: Barras Agrupadas (Fallecidos vs Supervivientes por clase) ---
class GroupedBarChart(BaseChart):
    def render(self, data):

        # Data: Pclass, Died, Survived
        df_pd = data.to_pandas()
        df_pd['Pclass'] = df_pd['Pclass'].astype(str)
        classes = df_pd['Pclass'].tolist()
        
        source = ColumnDataSource(data=df_pd)

        p = figure(x_range=classes, height=350, title=self.title,
                   x_axis_label="Clase", y_axis_label="Cantidad")

        # Barras de fallecidos
        p.vbar(x=dodge('Pclass', -0.15, range=p.x_range), top='Died', width=0.25, source=source,
               color="#e84d60", legend_label="Fallecidos")

        # Barras de sobrevivientes
        p.vbar(x=dodge('Pclass',  0.15, range=p.x_range), top='Survived', width=0.25, source=source,
               color="#718dbf", legend_label="Sobrevivientes")

        # Etiquetas para fallecidos
        labels_died = LabelSet(x=dodge('Pclass', -0.15, range=p.x_range), y='Died', text='Died',
                               level='glyph', y_offset=5, source=source, text_align='center', text_font_size="8pt")
        # Etiquetas para sobrevivientes
        labels_survived = LabelSet(x=dodge('Pclass', 0.15, range=p.x_range), y='Survived', text='Survived',
                                   level='glyph', y_offset=5, source=source, text_align='center', text_font_size="8pt")

        p.add_layout(labels_died)
        p.add_layout(labels_survived)

        p.x_range.range_padding = 0.1
        p.legend.location = "top_left"
        p.legend.orientation = "horizontal"
        return p

# --- Gráfico 5: Barras Apiladas (Stacked) ---
class StackedBarChart(BaseChart):
    def render(self, data):
        # Añadimos una columna con el total para usarla en la etiqueta
        data_with_total = data.with_columns((pl.col("Died") + pl.col("Survived")).alias("Total"))
        source = ColumnDataSource(data_with_total.to_pandas())
        classes = source.data['Pclass']
        
        stats = ["Died", "Survived"]
        colors = ["#e84d60", "#718dbf"]

        p = figure(x_range=classes, height=350, title=self.title,
                   x_axis_label="Clase", y_axis_label="Total")

        p.vbar_stack(stats, x='Pclass', width=0.5, color=colors, source=source,
                     legend_label=["Fallecidos", "Sobrevivientes"])

        # Añadimos una etiqueta con el valor total en la parte superior de la barra apilada
        labels = LabelSet(x='Pclass', y='Total', text='Total', level='glyph',
                          x_offset=0, y_offset=5, source=source,
                          text_align='center', text_font_size="8pt")
        p.add_layout(labels)

        p.legend.location = "top_left"
        return p
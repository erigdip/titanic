from abc import ABC, abstractmethod
import polars as pl
import os

# --- ABSTRACCIÓN: Definimos una plantilla base ---
class AbstractDataManager(ABC):
    @abstractmethod
    def load_data(self):
        pass

    @abstractmethod
    def clean_data(self):
        pass

# --- ENCAPSULAMIENTO: La clase concreta maneja la lógica interna ---
class TitanicModel(AbstractDataManager):
    def __init__(self, file_path: str):
        self._file_path = file_path
        self._df = None  # Atributo protegido

    def load_data(self):
        """Carga el CSV usando Polars."""
        if not os.path.exists(self._file_path):
            raise FileNotFoundError(f"El archivo {self._file_path} no existe.")
        
        # Leemos el CSV
        self._df = pl.read_csv(self._file_path)
        return self._df

    def clean_data(self):
        """Manejo de datos faltantes (específicamente Edad)."""
        if self._df is None:
            raise ValueError("Datos no cargados. Ejecuta load_data() primero.")

        # Rellenar nulos en 'Age' con el promedio (mean)
        mean_age = self._df["Age"].mean()
        self._df = self._df.with_columns(
            pl.col("Age").fill_null(mean_age)
        )

    # Métodos específicos para obtener datos preparados para cada gráfico (Getters)
    
    def get_survival_stats(self):
        """Retorna conteo de sobrevivientes y fallecidos."""
        # 0 = Died, 1 = Survived
        return self._df.group_by("Survived").len()

    def get_age_data(self):
        """Retorna la columna de edades."""
        return self._df["Age"]

    def get_class_counts(self):
        """Retorna pasajeros por clase."""
        # Mapeamos Pclass a etiquetas de texto para mayor claridad
        class_counts = self._df.group_by("Pclass").len().sort("Pclass")
        return class_counts.with_columns(
            pl.col("Pclass").cast(pl.String).replace({
                "1": "Primera",
                "2": "Segunda",
                "3": "Tercera"
            })
        )

    def get_survival_by_class(self):
        """Datos para barras agrupadas y apiladas."""
        # Creamos una columna temporal con las etiquetas de texto para no afectar el join
        df_with_labels = self._df.with_columns(
            pl.col("Pclass").cast(pl.String).replace({"1": "Primera", "2": "Segunda", "3": "Tercera"}).alias("PclassLabel")
        )
        # Pivot para tener: Pclass, count_died (0), count_survived (1)
        # Nota: Polars pivot devuelve columnas por los valores de 'Survived'
        pivot_df = self._df.group_by(["Pclass", "Survived"]).len()
        
        # Separamos en dos dataframes y unimos para facilitar a Bokeh
        died = pivot_df.filter(pl.col("Survived") == 0).select(["Pclass", "len"]).rename({"len": "Died"})
        survived = (pivot_df.filter(pl.col("Survived") == 1).select(["Pclass", "len"]).rename({"len": "Survived"}))
        
        # Unimos por Pclass y ordenamos
        result = died.join(survived, on="Pclass", how="outer").fill_null(0).sort("Pclass").with_columns(
            pl.col("Pclass").cast(pl.String).replace({
                "1": "Primera",
                "2": "Segunda",
                "3": "Tercera"
            })
        )
        return result
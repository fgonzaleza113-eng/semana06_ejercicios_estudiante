"""FILTRO 3 · GUIADO — Filtrar con UNA condición

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Muestre la condición datos["Año"] >= 2010 sola. Observe: salen True y False.
  3. Use esa condición dentro de datos[...] y guárdela en desde_2010.
  4. Guarde en muchos_nacimientos los años con más de 80000 nacimientos.
  5. Muestre ambas tablas y cuántas filas tiene cada una.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g3
"""

# Eimport pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

condicion = datos["Año"] >= 2010
print(condicion)

desde_2010 = datos[condicion]
muchos_nacimientos = datos[datos["Nacimientos"] > 80000]

print(desde_2010)
print(muchos_nacimientos)

print("Filas desde 2010:", len(desde_2010))
import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

condicion = datos["Año"] >= 2010
print(condicion)

desde_2010 = datos[condicion]
muchos_nacimientos = datos[datos["Nacimientos"] > 80000]

print(desde_2010)
print(muchos_nacimientos)

print("Filas desde 2010:", len(desde_2010))
print("Filas con más de 80000 nacimientos:", len(muchos_nacimientos))
"""FILTRO 4 · GUIADO — DOS condiciones
Regla: cada condición va entre paréntesis.  &  significa "y",  |  significa "o".

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. noventas: años desde 1990 Y hasta 1999.
  3. extremos: más de 80000 nacimientos O más de 25000 defunciones.
  4. setentas: años de 1970 a 1979 usando between.
  5. Muestre las tres tablas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g4
"""

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

noventas = datos[(datos["Año"] >= 1990) & (datos["Año"] <= 1999)]

extremos = datos[
    (datos["Nacimientos"] > 80000) |
    (datos["Defunciones"] > 25000)
]

setentas = datos[datos["Año"].between(1970, 1979)]

print("Años 1990 a 1999:")
print(noventas)

print("\nValores extremos:")
print(extremos)

print("\nAños 1970 a 1979:")
print(setentas)


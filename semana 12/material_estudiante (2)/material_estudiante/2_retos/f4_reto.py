"""FILTRO 4 · RETO — Combine condiciones
Cargue el CSV en datos y cree:

  dos_mil     años del 2000 al 2009
  criticos    menos de 60000 nacimientos Y más de 25000 defunciones
  orillas     años anteriores a 1955 O posteriores a 2020
  intermedios desde el año 2000, con nacimientos entre 70000 y 75000

RESULTADO ESPERADO: criticos tiene 5 filas y orillas tiene 9.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r4
"""

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

dos_mil = datos[(datos["Año"] >= 2000) & (datos["Año"] <= 2009)]

criticos = datos[
    (datos["Nacimientos"] < 60000) &
    (datos["Defunciones"] > 25000)
]

orillas = datos[
    (datos["Año"] < 1955) |
    (datos["Año"] > 2020)
]

intermedios = datos[
    (datos["Año"] >= 2000) &
    (datos["Nacimientos"].between(70000, 75000))
]

print("Años 2000 a 2009:")
print(dos_mil)
print("Cantidad de filas:", len(dos_mil))

print("\nRegistros críticos:")
print(criticos)
print("Cantidad de filas:", len(criticos))

print("\nRegistros de las orillas:")
print(orillas)
print("Cantidad de filas:", len(orillas))

print("\nRegistros intermedios:")
print(intermedios)
print("Cantidad de filas:", len(intermedios))


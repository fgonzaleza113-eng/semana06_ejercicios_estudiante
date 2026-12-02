"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

import pandas as pd
from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]

saldo_bajo = datos.loc[datos["Saldo"] < 30000, ["Año", "Saldo"]]

ordenadas = datos.sort_values("Saldo")

print("Saldos menores de 30000:")
print(saldo_bajo)

print("\nPrimeras 5 filas ordenadas por Saldo:")
print(ordenadas.head())


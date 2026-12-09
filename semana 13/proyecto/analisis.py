"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE su respuesta con return.
Dentro de las funciones: no use print ni input, y no lea el CSV.
La tabla que reciben ya trae la columna "Saldo".

FUNCIÓN GUIADA
  1. filtrar_periodo(datos, inicio, fin)
       Devuelva solo las filas cuyo Año esté entre inicio y fin, ambos incluidos.

RETOS
  2. anios_saldo_menor(datos, limite)
       Devuelva las filas con Saldo menor que limite, mostrando solo las columnas
       "Año" y "Saldo".

  3. resumen(datos)
       Devuelva un diccionario con estas claves exactas:
         "anios"                → cantidad de registros
         "total_nacimientos"    → suma de los nacimientos
         "total_defunciones"    → suma de las defunciones
         "promedio_nacimientos" → promedio de los nacimientos

  4. anio_mayor(datos, columna)
       Busque la fila con el valor más alto en esa columna y devuelva una tupla
       (año, valor). Los dos deben ser números enteros.

  5. mi_pregunta(datos)                      ← LA INVENTA USTED
       Invente UNA pregunta propia sobre estos datos y respóndala con código.
       - Escriba la pregunta, en una oración, como docstring de la función.
       - Devuelva algo (tabla, número, diccionario o tupla); no use print.
       - No modifique la tabla recibida.
       - Debe funcionar con cualquier tabla de este formato.
       - No puede repetir una función que ya existe en el proyecto.

PRUEBAS
  6. Al final, dentro de  if __name__ == "__main__":
       - Pida la tabla a datos.py (importe preparar_datos). Si es None, no siga.
       - Llame a cada función y muestre lo que devuelve.

Ejecute:  python proyecto/analisis.py
Compruebe: python verificar.py analisis

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""


from datos import preparar_datos


# 1. Filtrar un periodo
def filtrar_periodo(datos, inicio, fin):
    return datos[datos["Año"].between(inicio, fin)].copy()


# 2. Años con saldo menor al límite
def anios_saldo_menor(datos, limite):
    return datos.loc[
        datos["Saldo"] < limite,
        ["Año", "Saldo"]
    ].copy()


# 3. Resumen general
def resumen(datos):
    return {
        "anios": int(len(datos)),
        "total_nacimientos": int(datos["Nacimientos"].sum()),
        "total_defunciones": int(datos["Defunciones"].sum()),
        "promedio_nacimientos": float(datos["Nacimientos"].mean())
    }


# 4. Año con el valor más alto
def anio_mayor(datos, columna):
    fila = datos.loc[datos[columna].idxmax()]
    return (int(fila["Año"]), int(fila[columna]))


# 5. Mi pregunta propia
def mi_pregunta(datos):
    """¿En cuántos años los nacimientos superaron las defunciones?"""
    return int(
        (datos["Nacimientos"] > datos["Defunciones"]).sum()
    )


# 6. Pruebas de las funciones
if __name__ == "__main__":

    datos = preparar_datos()

    if datos is not None:

        print("1. Filtrar periodo 1983 a 1991")
        print(filtrar_periodo(datos, 1983, 1991))

        print("\n2. Años con saldo menor a 30000")
        print(anios_saldo_menor(datos, 30000))

        print("\n3. Resumen general")
        print(resumen(datos))

        print("\n4. Año récord de nacimientos")
        print(anio_mayor(datos, "Nacimientos"))

        print("\nAño récord de defunciones")
        print(anio_mayor(datos, "Defunciones"))

        print("\n5. Mi pregunta:")
        print(mi_pregunta.__doc__)
        print("Respuesta:", mi_pregunta(datos))


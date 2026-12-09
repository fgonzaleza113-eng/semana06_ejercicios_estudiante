"""PROYECTO · PARTE 4 (GUIADA) — app.py: el menú que une todo
Este es el ÚNICO archivo que conversa con la persona: usa input, muestra resultados
y abre las ventanas de los gráficos. No hace cálculos ni filtros propios: los pide.

PASOS
  1. Importe lo necesario de datos (preparar_datos), de analisis y de graficos,
     y pyplot de matplotlib con el alias plt.

  2. Las imágenes se guardan en la carpeta del proyecto: arme cada nombre con la
     carpeta de ESTE archivo (use __file__ y .parent).

  3. Función main()
       a. Pida la tabla con preparar_datos. Si es None, termine.
       b. Repita este menú hasta que elijan 0:
            1. Resumen general
            2. Ver un periodo                   (pide año inicial y final)
            3. Años con saldo menor que un límite
            4. Año récord de nacimientos y de defunciones
            5. Mi pregunta                      (muestre la pregunta y su respuesta)
            6. Gráfico de tendencia             (guarda grafico.png y lo muestra)
            7. Gráfico de un periodo            (pide los años; guarda grafico_periodo.png)
            8. Barras del saldo de un periodo   (pide los años; guarda grafico_saldo.png)
            0. Salir
       c. Si escriben letras donde va un número, el programa no debe caerse:
          avise y vuelva al menú (try/except ValueError).
       d. Si la opción no existe, avise.

  4. Llame a main() dentro de  if __name__ == "__main__":

Ejecute:  python proyecto/app.py
Compruebe: python verificar.py app

© 2026 Prof. Andrés Mena Abarca · TD10 Programación · Material de uso educativo.
"""

# Escriba TODO su cód


# Importar las funciones de datos.py
from datos import preparar_datos

# Importar las funciones de analisis.py
from analisis import filtrar_periodo
from analisis import anios_saldo_menor
from analisis import resumen
from analisis import anio_mayor
from analisis import mi_pregunta

# Importar las funciones de graficos.py
from graficos import graficar_tendencia
from graficos import graficar_periodo
from graficos import graficar_saldo

import matplotlib.pyplot as plt
from pathlib import Path


# Funcion principal
def main():

    df = preparar_datos()  # Invoco la funcion preparar_datos()

    if df is None:
        return

    carpeta = Path(__file__).parent

    while True:

        print("\n===== MENU PRINCIPAL =====")
        print("1. Resumen general")
        print("2. Ver un periodo")
        print("3. Años con saldo menor que un limite")
        print("4. Año record de nacimientos y defunciones")
        print("5. Mi pregunta")
        print("6. Grafico de tendencia")
        print("7. Grafico de un periodo")
        print("8. Barras del saldo de un periodo")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ").strip()

        try:

            if opcion == "1":

                reporte = resumen(df)
                print("Resumen general:")
                print(reporte)

            elif opcion == "2":

                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))

                periodo = filtrar_periodo(df, inicio, fin)
                print(periodo)

            elif opcion == "3":

                limite = int(input("Ingrese el limite: "))

                resultado = anios_saldo_menor(df, limite)
                print(resultado)

            elif opcion == "4":

                print("Record de nacimientos:")
                print(anio_mayor(df, "Nacimientos"))

                print("Record de defunciones:")
                print(anio_mayor(df, "Defunciones"))

            elif opcion == "5":

                print(mi_pregunta.__doc__)
                print(mi_pregunta(df))

            elif opcion == "6":

                archivo = carpeta / "grafico.png"

                graficar_tendencia(df, archivo)
                plt.show()

            elif opcion == "7":

                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))

                archivo = carpeta / "grafico_periodo.png"

                graficar_periodo(df, inicio, fin, archivo)
                plt.show()

            elif opcion == "8":

                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))

                archivo = carpeta / "grafico_saldo.png"

                graficar_saldo(df, inicio, fin, archivo)
                plt.show()

            elif opcion == "0":

                print("Fin del programa")
                break

            else:

                print("Opcion incorrecta")

        except ValueError:

            print("Ingrese un numero valido")


# Invocar la funcion principal
if __name__ == "__main__":

    main()

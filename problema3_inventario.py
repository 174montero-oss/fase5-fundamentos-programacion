# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula cuantas unidades se deben solicitar para alcanzar
    el stock minimo requerido.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de inventario:
# [Codigo, Nombre del articulo, Stock actual, Stock minimo requerido]
inventario = [
    [101, "Cuadernos", 10, 20],
    [102, "Lapiceros", 30, 15],
    [103, "Carpetas", 5, 12],
    [104, "Borradores", 8, 10],
    [105, "Marcadores", 25, 20]
]


def mostrar_reporte(matriz):
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 68)
    print("{:<10} {:<18} {:>12} {:>12} {:>12}".format(
        "Codigo", "Articulo", "Stock actual", "Stock minimo", "A pedir"
    ))
    print("-" * 68)

    for articulo in matriz:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(
            stock_actual, stock_minimo
        )

        print("{:<10} {:<18} {:>12} {:>12} {:>12}".format(
            codigo, nombre, stock_actual, stock_minimo, cantidad_pedir
        ))

    print("-" * 68)
    print("Nota: cuando el stock actual es igual o superior al minimo,")
    print("la cantidad a pedir es cero.")


# Ejecucion principal del programa
mostrar_reporte(inventario)

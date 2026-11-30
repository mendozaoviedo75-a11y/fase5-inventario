"""
Universidad Nacional Abierta y a Distancia (UNAD)
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Gestión de inventario - cálculo de cantidad a reabastecer

Estudiante: David Antonio Mendoza Oviedo
"""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta que se debe pedir de un artículo.

    Si el stock actual es menor que el stock mínimo requerido,
    se pide la diferencia (stock_minimo - stock_actual).
    Si el stock actual es mayor o igual al mínimo, no se pide nada (0).
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir


def generar_informe(inventario):
    """
    Recorre la matriz de inventario y muestra, para cada artículo,
    el nombre y la cantidad exacta que debe solicitarse.
    """
    print("=" * 55)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)
    print(f"{'Código':<10}{'Artículo':<20}{'Cant. a pedir':<15}")
    print("-" * 55)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<10}{nombre:<20}{cantidad:<15}")

    print("=" * 55)


# Datos iniciales: matriz con al menos 5 artículos
# Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Tornillos 1/4", 50, 100],
    ["A002", "Cable UTP (m)", 200, 150],
    ["A003", "Fusibles 5A", 10, 40],
    ["A004", "Cinta aislante", 30, 30],
    ["A005", "Conectores RJ45", 5, 60],
]

generar_informe(inventario)

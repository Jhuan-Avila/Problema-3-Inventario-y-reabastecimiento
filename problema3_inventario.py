"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 3: Inventario y reabastecimiento

Formato de cada fila de la matriz:
[Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
"""

# Posiciones de cada dato dentro de una fila (evita "números mágicos")
COD = 0
NOMBRE = 1
STOCK_ACTUAL = 2
STOCK_MINIMO = 3


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo.

    - Si stock_actual < stock_minimo: stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo: 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    """Recorre la matriz y muestra el nombre de cada artículo
    con la cantidad exacta que debe ser solicitada."""
    print("=" * 60)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 60)
    print(f"{'Artículo':<25}{'Stock':>8}{'Mínimo':>9}{'A pedir':>10}")
    print("-" * 60)

    total_articulos_a_pedir = 0
    for fila in inventario:
        cantidad = calcular_cantidad_a_pedir(fila[STOCK_ACTUAL], fila[STOCK_MINIMO])
        print(f"{fila[NOMBRE]:<25}{fila[STOCK_ACTUAL]:>8}{fila[STOCK_MINIMO]:>9}{cantidad:>10}")
        if cantidad > 0:
            total_articulos_a_pedir += 1

    print("-" * 60)
    print(f"Artículos que requieren reabastecimiento: {total_articulos_a_pedir} "
          f"de {len(inventario)}")


def main():
    # Matriz de inventario (6 artículos; el mínimo exigido es 5)
    # [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Teclado USB", 12, 20],      # pedir 8
        ["A002", "Mouse óptico", 30, 25],     # pedir 0
        ["A003", "Monitor 24 pulgadas", 5, 10],  # pedir 5
        ["A004", "Cable HDMI", 15, 15],       # pedir 0 (igual al mínimo)
        ["A005", "Memoria USB 32GB", 0, 40],  # pedir 40
        ["A006", "Disco duro 1TB", 7, 6],     # pedir 0
    ]

    generar_informe(inventario)


if __name__ == "__main__":
    main()

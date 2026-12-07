# Estudiante: Jose Libardo Herrera Loro
# Grupo: 213022_675
# Programa: Ingeniería de Sistemas
# Centro: Ibagué (CCAV Ibagué)
# Curso: Fundamentos de Programacion (213022) - Fase 5 (Problema 3)


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula las unidades a reabastecer si el stock actual es menor al minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte_reabastecimiento(matriz_inventario):
    """Recorre la matriz de inventario e imprime el reabastecimiento por articulo."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for fila in matriz_inventario:
        _codigo, nombre_articulo, stock_actual, stock_minimo = fila
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Articulo: {nombre_articulo} | Cantidad a pedir: {cantidad_pedir}")


def main():
    # Matriz con 5 articulos: [codigo, nombre_articulo, stock_actual, stock_minimo]
    inventario = [
        ["A01", "Arroz", 8, 15],
        ["A02", "Aceite", 20, 12],
        ["A03", "Azucar", 10, 10],
        ["A04", "Cafe", 4, 14],
        ["A05", "Leche", 6, 9],
    ]
    mostrar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()



# 📦 Auditoría de Inventario y Reabastecimiento

# Matriz con 5 artículos: [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Arroz", 10, 20],
    ["A002", "harina", 50, 30],
    ["A003", "atun", 5, 15],
    ["A004", "jabon", 25, 25],
    ["A005", "leche", 12, 20]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Generar lista de pedidos
def generar_lista_pedidos(inventario):
    print("📋 Lista de pedidos necesarios:\n")
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
        print(f"- {nombre}: {cantidad_pedir} unidades a solicitar")

# Ejecutar auditoría
generar_lista_pedidos(inventario)

# =====================================================
# Programa: Control de Reabastecimiento de Inventario
# Fase 5: Evaluación Final POA
# =====================================================

# --------------------------
# PASO 1: Crear la matriz con al menos 5 artículos
# Formato: [Código, Nombre, Stock actual, Stock mínimo]
# --------------------------
inventario = [
    ["ART001", "Arroz libra", 15, 20],
    ["ART002", "Aceite 500ml", 8, 10],
    ["ART003", "Azúcar libra", 25, 15],
    ["ART004", "Café libra", 12, 12],
    ["ART005", "Pan paquete", 3, 10]
]

# --------------------------
# PASO 2: Función para calcular cantidad a pedir
# --------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina cuántas unidades se deben reabastecer de un artículo"""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# --------------------------
# PASO 3: Procesar el inventario y mostrar resultados
# --------------------------
print("=" * 55)
print(" SISTEMA DE CONTROL DE REABASTECIMIENTO")
print("=" * 55)
print(f"{'Artículo':<25} {'Cantidad a pedir':>15}")
print("-" * 55)

# Recorremos cada artículo del inventario
for articulo in inventario:
    codigo, nombre, stock_actual, stock_minimo = articulo
    cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
    
    # Mostramos solo si hay que pedir, o todos los registros
    print(f"{nombre:<25} {cantidad_pedir:>15}")

print("-" * 55)
print(" Proceso finalizado correctamente")
print("=" * 55)
 
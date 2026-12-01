
# Fase 5 - Evaluación Final POA
# Problema 2 - Promociones en el menú de un restaurante
# Estudiante: Freddy Julián Naranjo Guerrero

# Constantes de la promoción
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 25000
DESCUENTO = 0.15

# Matriz de productos del restaurante
productos = [
    ["Bandeja paisa", "Platos fuertes", 35000],
    ["Pechuga a la plancha", "Platos fuertes", 28000],
    ["Arroz con pollo", "Platos fuertes", 25000],
    ["Hamburguesa", "Comidas rápidas", 30000],
    ["Jugo natural", "Bebidas", 8000],
    ["Flan de caramelo", "Postres", 12000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == CATEGORIA_OBJETIVO and precio > UMBRAL:
        precio_final = precio * (1 - DESCUENTO)
    else:
        precio_final = precio

    return precio_final


# Presentación de los resultados
print("=" * 65)
print("       PROMOCIONES DEL MENÚ DEL RESTAURANTE")
print("=" * 65)

# Recorrido de la matriz de productos
for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)
    ahorro = precio_base - precio_final

    print(f"Producto: {nombre}")
    print(f"Categoría: {categoria}")
    print(f"Precio base: ${precio_base:,.0f}")
    print(f"Descuento: ${ahorro:,.0f}")
    print(f"Precio final: ${precio_final:,.0f}")
    print("-" * 65)

print("Proceso finalizado correctamente.")

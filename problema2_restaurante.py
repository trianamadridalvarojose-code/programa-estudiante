# ==========================================
# PROGRAMA: PROMOCION MENU RESTAURANTE
# ==========================================

# Matriz de productos
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Sushi", "Japonesa", 45000],
    ["Pasta", "Italiana", 30000],
    ["Tacos", "Mexicana", 22000]
]

# Categoria objetivo para la promocion
categoria_objetivo = "Comida Rapida"

# Precio minimo para aplicar descuento
umbral_precio = 24000

# Funcion para calcular precio final
def calcular_precio_final(categoria, precio):

    # Verificar condiciones
    if categoria == categoria_objetivo and precio > umbral_precio:

        descuento = precio * 0.15
        precio_final = precio - descuento

    else:
        precio_final = precio

    return precio_final


# Mostrar resultados
print("====== MENU DEL RESTAURANTE ======\n")

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)
    print("----------------------------------")
    
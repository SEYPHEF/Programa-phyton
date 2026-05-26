# ----------------------------------------------------------------
# Nombre del estudiante: Alvaro Jose Rubio Mejia
# Grupo:  213022_24
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# ==========================================
# MÓDULOS (FUNCIONES)
# ==========================================

def calcular_precio_final(precio_base, categoria_producto, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento 
    si cumple con la categoría objetivo y supera el precio umbral.
    """
    if categoria_producto == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        return precio_final
    else:
        # Mantiene el precio base si no se cumplen las condiciones
        return precio_base

# ==========================================
# BLOQUE PRINCIPAL (PROGRAMA)
# ==========================================

def main():
    # 1. Uso de arreglos/matrices: [Nombre del Producto, Categoría, Precio Base]
    # Se crea una matriz con 6 productos de diversas categorías
    menu = [
        ["Hamburguesa Sencilla", "Plato Fuerte", 18000],
        ["Churrasco", "Plato Fuerte", 35000],
        ["Jugo Natural", "Bebida", 7000],
        ["Cerveza Artesanal", "Bebida", 12000],
        ["Tiramisú", "Postre", 15000],
        ["Cheesecake", "Postre", 18000]
    ]

    # Parámetros de la promoción definidos por la lógica de negocio
    categoria_en_promocion = "Plato Fuerte"
    umbral_precio = 20000

    print("=" * 60)
    print(" " * 15 + "MENÚ DEL RESTAURANTE" + " " * 15)
    print("=" * 60)
    print(f"PROMOCIÓN ACTIVA: 15% de descuento en la categoría '{categoria_en_promocion}'")
    print(f"para productos con precio base mayor a ${umbral_precio}\n")

    # 2. Salida: Iterar sobre la matriz para procesar y mostrar cada producto
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # Llamado al módulo para calcular el precio
        precio_final = calcular_precio_final(precio_base, categoria, categoria_en_promocion, umbral_precio)

        # Formateo de la salida
        if precio_final < precio_base:
            mensaje_promo = "(¡Promoción aplicada!)"
        else:
            mensaje_promo = ""

        print(f"Producto: {nombre.ljust(20)} | Categoría: {categoria.ljust(12)}")
        print(f"Precio Base: ${precio_base:,.0f} | Precio Final: ${precio_final:,.0f} {mensaje_promo}")
        print("-" * 60)

# Ejecución del programa estructurado
if __name__ == "__main__":
    main()
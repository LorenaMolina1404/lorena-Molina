# lorena-Molina
 # Fase 5 - Evaluación Final POA 
# Curso: Fundamentos de Programación (213022) 
# Problema 2: Aplicación de promoción a productos de un restaurante 
# Matriz del menú: [Nombre del producto, Categoría, Precio base] 
menu = [ 
 ["Hamburguesa especial", "Platos fuertes", 32000], 
 ["Pasta Alfredo", "Platos fuertes", 28000], 
 ["Limonada natural", "Bebidas", 8000], 
 ["Cheesecake", "Postres", 12000], 
 ["Ensalada César", "Ensaladas", 18000], 
 ["Sopa de verduras", "Sopas", 14000] 
] 
# Parámetros de la promoción definidos para este ejercicio 
CATEGORIA_OBJETIVO = "Platos fuertes" 
UMBRAL_PRECIO = 25000 
PORCENTAJE_DESCUENTO = 0.15 
def calcular_precio_final(producto, categoria_objetivo, umbral): 
 """ 
 Calcula el precio final de un producto. 
 Aplica 15 % de descuento si pertenece a la categoría objetivo 
 y su precio base es mayor que el umbral. En otro caso conserva 
 el precio base. 
 """ 
 nombre, categoria, precio_base = producto 
 if categoria == categoria_objetivo and precio_base > umbral: 
 precio_final = precio_base * (1 - PORCENTAJE_DESCUENTO) 
 else: 
 precio_final = precio_base 
 return precio_final 
def mostrar_informe(matriz_menu): 
 """Recorre el menú y presenta precio base y precio final.""" 
 print("\n========== PROMOCIÓN DEL RESTAURANTE ==========") 
 print(f"Categoría con promoción: {CATEGORIA_OBJETIVO}") 
 print(f"Condición de precio: mayor a ${UMBRAL_PRECIO:,.0f}") 
 print(f"Descuento aplicado: {PORCENTAJE_DESCUENTO * 100:.0f}%") 
 print("-" * 72) 
 print(f"{'PRODUCTO':25} {'PRECIO BASE':>15} {'PRECIO FINAL':>17} {'PROMOCIÓN':>12}") 
 print("-" * 72) 
 for producto in matriz_menu: 
 nombre, categoria, precio_base = producto 
 precio_final = calcular_precio_final( 
 producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO 
 ) 
 if precio_final < precio_base: 
 estado = "Sí" 
 else:


 estado = "No" 
 print( 
 f"{nombre:25} ${precio_base:>13,.0f} " 
 f"${precio_final:>15,.0f} {estado:>12}" 
 ) 
 print("-" * 72) 
# Programa principal 
if __name__ == "__main__": 
 mostrar_informe(menu)


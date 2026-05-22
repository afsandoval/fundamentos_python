# Actividad 1: Inventario de la Tienda Escolar

from math import prod


productos = ["Cuadernos", "Lápices", "Borradores", "Colores", "Reglas", "Mochilas"]
precios = [5000, 1000, 1000, 2000, 3000, 10000]
cantidades = [50, 100, 75, 60, 40, 30]
cantidad_productos = len(productos)

print("Inventario de la Tienda Escolar:"
      "\nProductos:", productos,
      "\nPrecios:", precios,
      "\nCantidades:", cantidades,
      "\nCantidad de productos:", cantidad_productos)

print(f"El producto: {productos[0]} tiene un precio de {precios[0]} y una cantidad disponible de {cantidades[0]}")
print(f"El producto: {productos[1]} tiene un precio de {precios[1]} y una cantidad disponible de {cantidades[1]}")
print(f"El producto: {productos[2]} tiene un precio de {precios[2]} y una cantidad disponible de {cantidades[2]}")
print(f"El producto: {productos[3]} tiene un precio de {precios[3]} y una cantidad disponible de {cantidades[3]}")
print(f"El producto: {productos[4]} tiene un precio de {precios[4]} y una cantidad disponible de {cantidades[4]}")
print(f"El producto: {productos[5]} tiene un precio de {precios[5]} y una cantidad disponible de {cantidades[5]}")

print(type(productos)) # <class 'list'>
print(type(productos[0])) # <class 'str'>


      

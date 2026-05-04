# Operadores Aritméticos

a = 3
b = 2

# Suma
suma = a + b
print(f"La suma de {a} y {b} es: {suma}")

# Resta
resta = a - b
print(f"La resta de {a} y {b} es: {resta}") 

# Multiplicación
multiplicacion = a * b 
print(f"La multiplicación de {a} y {b} es: {multiplicacion}")

# División flotante o decimal
division = a / b
print(f"La división de {a} entre {b} es: {division}")

# División entera
division = a // b
print(f"La división entera de {a} entre {b} es: {division}")

# Módulo o residuo
modulo = a % b
print(f"El módulo de {a} entre {b} es: {modulo}")

# Potencia o exponenciación 
potencia = a ** b
print(f"{a} elevado a la {b} es: {potencia}")

# Precedencia de operadores
resultado = a + b * 2
print(f"El resultado de la operación {a} + {b} * 2 es: {resultado}")

resultado_2 = (a + b) * 2
print(f"El resultado de la operación ({a} + {b}) * 2 es: {resultado_2}")

resultado_3 = a * b // 3
print(f"El resultado de la operación {a} * {b} // 3 es: {resultado_3}")

resultado_4 = (a * b) // 3
print(f"El resultado de la operación ({a} * {b}) // 3 es: {resultado_4}")

resultado_5 = a * (b // 3)
print(f"El resultado de la operación {a} * ({b} // 3) es: {resultado_5}")   

ejercicio = ((a + b) * (a - b) / (a * b)) - ((a ** b) % 3)
# ejercicio = ((3 + 2) * (3 - 2) / (3 * 2)) - ((3 ** 2 ) % 3)
# ejercicio = (5 * 1 / 6) - (9 % 3)
# ejercicio = (5 / 6) - 0
# ejercicio = 0.8333333333333334

print(f"El resultado de la operación ({a} + {b}) * ({a} - {b}) / ({a} * {b}) es: {ejercicio}")  

# Librerias de Matematicas

import math

print(math.pi)
print(math.e)
print(math.sqrt(16))

import random

random.random() # Numero aleatorio entre 0 y 1
numero_aleatorio = random.randint(1, 10) # Numero aleatorio entre 1 y 10
print(numero_aleatorio)




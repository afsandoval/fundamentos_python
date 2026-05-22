#TUPLAS

# Estructura de una Tupla

# Indice:    0             1              2
tupla = ("elemento_1", "elemento_2", "elemento_3")
print(type(tupla))  # <class 'tuple'>

tupla_2 = "a", "b", "c"
print(type(tupla_2))  # <class 'tuple'>

tupla_3 = ("Hola",)
print(type(tupla_3))  # <class 'tuple'>

tupla_4 = tuple("Hola")
print(tupla_4)  # ('H', 'o', 'l', 'a')

tuplas_mixta = ("Hola", 123, 3.14, True, [1, 2, 3])
print(tuplas_mixta)


# TUPLA DE APRENDICES SENA ADSO

# Indice:       0         1          2          3          4
aprendices = ("Simon", "Camilo", "Santiago", "Valentina", "Laura")
print(aprendices)

# Acceder a un elemento de la tupla
print(aprendices[2])  # Santiago

# Modificar un elemento de la tupla
# aprendices[2] = "Daniel"  # Esto generará un error porque las tuplas son inmutables

# Consutar rangos de elementos de la tupla
print(aprendices[0:2])  # ('Simon', 'Camilo')
print(aprendices[1:4])  # ('Camilo', 'Santiago', 'Valentina')
print(aprendices[1:])   # ('Camilo', 'Santiago', 'Valentina', 'Laura')

# Sumar 2 tuplas
tupla_1 = (1, 2, 3)
tupla_2 = (4, 5, 6)
tupla_suma = tupla_1 + tupla_2
print(tupla_suma)  # (1, 2, 3, 4, 5, 6)

# Multiplicar una tupla
tupla_multiplicada = tupla_1 * 3
print(tupla_multiplicada)  # (1, 2, 3, 1, 2, 3, 1, 2, 3)


# Metodos de las tuplas

# Medir el largo con len()
print(len(aprendices))  # 5

# Contar elementos repetidos en una tupla con count
print(aprendices.count("Camilo"))  # 1

# Obtener el indice de un elemento con index
print(aprendices.index("Valentina"))  # 3

# Modificar una tupla en una lista

print(type(aprendices))  # <class 'tuple'>
aprendices_lista = list(aprendices) # Convertimos la tupla a una lista para poder modificarla
print(type(aprendices_lista))  # <class 'list'>
aprendices_lista.append("Felipe") # Agregamos un nuevo elemento a la lista para verificar que no afecta a la tupla original
print(aprendices_lista)

aprendices = tuple(aprendices_lista) # Convertimos la lista de nuevo a tupla para mantener la estructura original
print(aprendices)

# Comprobar pertenencia (in)

print("Simon" in aprendices)  # True
print("Andres" in aprendices)  # False

# Empaquetar tuplas

programa_1 = "ADSO"
programa_2 = "SST"
programa_3 = "Topografia"

tupla_programas = (programa_1, programa_2, programa_3)
print(tupla_programas)  # ('ADSO', 'SST', 'Topografia')

# Desempaquetar tuplas

tupla_desempaquetada = ("ADSO", "SST", "Topografia")
programa_1, programa_2, programa_3 = tupla_desempaquetada
print(programa_1)  # ADSO

# Ejercicio 2 desquempaquetar tuplas

tupla_ciudades = ("Bogota", "Medellin", "Cali", "Barranquilla", "Cartagena")

ciudad_1, *ciudad_2 = tupla_ciudades

print(ciudad_1)  # Bogota
print(ciudad_2)  # ['Medellin', 'Cali']

# Iterar sobre una tupla con un ciclo for
for ciudad in tupla_ciudades:
    print(ciudad)

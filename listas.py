# LISTAS

# Estructura de una Lista

# Indice:    0             1          2
listas = ["objeto_1", "objeto_2", "objeto_3"]
print(type(listas))  # <class 'list'>

listas_mixta = ["Hola", 123, 3.14, True, [1, 2, 3]]

# LISTA DE APRENDICES SENA ADSO

# Indice:       0         1          2          3          4

aprendices = ["Simon", "Camilo", "Santiago", "Valentina", "Laura"]
print(aprendices)

# Acceder a un elemento de la lista
print(aprendices[1])  # Camilo

# Modificar un elemento de la lista
aprendices[2] = "Daniel"
print(aprendices)

# Consutar rangos de elementos de la lista
print(aprendices[0:2])  # ['Simon', 'Camilo']
print(aprendices[:2])   # ['Simon', 'Camilo']
print(aprendices[2:4])  # ['Daniel', 'Valentina']
print(aprendices[2:5])   # ['Daniel', 'Valentina', 'Laura']
print(aprendices[0::2])  # ['Simon', 'Santiago', 'Laura']


aprendices_ficha_3321349 = ["Felipe", "Andres", "Sofia", "Camilo", "Valentina", "Daniela", "Sebastian", "Maria" ]
aprendices_ficha_2993648 = ["Felipe", "Juan", "Pedro", "Ana", "Lucia", "Miguel", "Elena", "Diego", "Isabella" ]

# Concatenar listas +
aprendices_adso = aprendices_ficha_3321349 + aprendices_ficha_2993648
print(aprendices_adso)

# Unir listas con extend

aprendices_ficha_3321349.extend(aprendices_ficha_2993648)
print(aprendices_ficha_3321349)

# Medir el largo con len()
longitud_adso = len(aprendices_adso)
print(f"La lista de aprendices ADSO tiene {longitud_adso} elementos.")  # 17

# Contar elementos repetidos en una lista con count
count_felipe = aprendices_adso.count("Felipe")
print(f"El nombre Felipe aparece {count_felipe} veces en la lista.")  # 2

# Obtener el indice de un elemento con index
indice_valentinda = aprendices_adso.index("Valentina")
print(f"El nombre Valentina se encuentra en el indice {indice_valentinda}.")

# Copiar una lista con Copy()
nueva_lista_adso = aprendices_adso.copy()
nueva_lista_adso.append("Messi") # Agregamos un nuevo elemento a la nueva lista para verificar que no afecta a la lista original
print(nueva_lista_adso)

# Agregar elementos (append e insert)
nueva_lista_adso.append("Falcao") # Agrega al final de la lista
nueva_lista_adso.insert(1, "James") # Agrega el elemento "James" en el indice 1, desplazando los demás elementos a la derecha
print(nueva_lista_adso)

# Eliminar elementos (remove y pop)
nueva_lista_adso.remove("Felipe") # Elimina la primera ocurrencia del elemento "Felipe"
print(nueva_lista_adso)

nueva_lista_adso.pop(6) # Elimina el elemento en el indice 6 (en este caso "Sebastian")
print(nueva_lista_adso)

# Comprobar pertenencia (in)

if "Messi" in nueva_lista_adso:
    print("Messi está en la lista de aprendices ADSO.")
else:
    print("Messi no está en la lista de aprendices ADSO.")

# Ordenar (sort y reverse)

nueva_lista_adso.sort() # Ordena la lista en orden alfabético
print(nueva_lista_adso)

nueva_lista_adso.reverse() # Invierte el orden de la lista
print(nueva_lista_adso)

nueva_lista_adso.clear() # Elimina todos los elementos de la lista
print(nueva_lista_adso) # []

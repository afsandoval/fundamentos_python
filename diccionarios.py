# Diccionarios (Caracteristicas a un Elemento)

# Creacion de un Diccionario

#Estructura de un Diccionario
diccionario = {
    "clave_1": "valor_1",
    "clave_2": "valor_2",
    "clave_3": "valor_3"
}

# Diccionario vacio
diccionario_vacio = {}

# Diccionario con elementos
diccionario_aprendiz = {
    "nombre": "Felipe",
    "apellido": "Sandoval",
    "programa": "ADSO",
    "ficha": "33211349",
    "edad":32
}

print(type(diccionario_aprendiz)) # class <dict>

# Obtener un valor del Diccionario
print(diccionario_aprendiz["programa"])
print(diccionario_aprendiz.get("programa"))


# Obtener solo las claves del Dicionario
print(diccionario_aprendiz.keys())

# Obtener solo los valores del Dicionario
print(diccionario_aprendiz.values())

# Obtener la clave y el valor
print(diccionario_aprendiz.items())

# Agregar un nuevo elemento al Diccionario
diccionario_aprendiz["correo"]= "afsandoval@sena.edu.co"

# Modificar un valor del Diccionario
diccionario_aprendiz["programa"] = "SST"
print(diccionario_aprendiz)


# Metodo UPDATE()
diccionario_aprendiz.update({"nombre":"Andres"}) # Modifica un elemento ya creado
diccionario_aprendiz.update({"ciudad":"Duitama"}) # Agrega un nuevo elemento
print(diccionario_aprendiz)


# Comprobar pertenencia (in)

if "ficha" in diccionario_aprendiz:
    print("ficha es una de las propiedades de este Diccionario")

# Recorrer un Diccionario con un ciclo for

# Recorrer solo las claves del Diccionario
for clave in diccionario_aprendiz.keys():
    print(clave)

# Recorrer solo los valores del Diccionario
for valor in diccionario_aprendiz.values():
    print(valor)

# Recorrer las claves y los valores del Diccionario
for clave, valor in diccionario_aprendiz.items():
    print(f"{clave}: {valor}")


# Eliminar Elementos en un Diccionario POP()

diccionario_aprendiz.popitem() # Elimina el ultimo elemento agregado
print(diccionario_aprendiz)

diccionario_aprendiz.pop("edad") # Elimina un elemento especifico
print(diccionario_aprendiz)

diccionario_aprendiz.clear() # Elimina todos los elementos del Diccionario
print(diccionario_aprendiz)


# Diccionarios Anidados

aprendices = {
    "aprendiz_1": {
        "nombre": "Felipe",
        "apellido": "Sandoval",
        "programa": "ADSO",
        "ficha": "33211349",
        "edad":32
    },
    "aprendiz_2": {
        "nombre": "Camilo",
        "apellido": "Gomez",
        "programa": "SST",
        "ficha": "33211350",
        "edad":28
    },
    "aprendiz_3": {
        "nombre": "Valentina",
        "apellido": "Lopez",
        "programa": "Topografia",
        "ficha": "33211351",
        "edad":25
    }
}

# Acceder a un valor en un Diccionario Anidado
print(aprendices["aprendiz_2"]["programa"])  # SST

# Recorrer un Diccionario Anidado con un ciclo for
for aprendiz, datos in aprendices.items():
    print(f"{aprendiz}:")
    for clave, valor in datos.items():
        print(f"  {clave}: {valor}")

        

    





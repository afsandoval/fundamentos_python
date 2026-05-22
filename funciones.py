# FUNCION: Bloque de codigo reutilizable que realiza una tarea específica.

# Definir una función
def nombre_funcion():
    print("Hola, soy una función")

# Llamar a la función
nombre_funcion()

# Función con parámetros

def saludar(nombre):
    return f"Hola, {nombre}, Bienvenido a la programacion con Funciones"

print(saludar("Felipe"))
print(saludar("Andres"))
print(saludar("Maria"))


# Operaciones matemáticas con funciones

# Funcion para SUMAR
def sumar (num_1,num_2):
    sumar = num_1 + num_2
    return sumar

print(sumar(5,3))


# Funcion para RESTAR
def restar (num_1, num_2):
    resta = num_1 - num_2
    return resta

print(restar(10,4))


# Funcion para MULTIPLICAR
def multiplicar (num_1, num_2):
    resultado = num_1 * num_2
    return resultado

print(multiplicar(10,4))


# Funcion para DIVIDIR
def dividir (num_1, num_2):
    resultado = num_1 / num_2
    return resultado

print(dividir(10,4))


# Ejercicio para Clasificar Edad

def clasificar_edad(edad):
    if edad < 18:
        if edad > 12 and edad < 18:
            print("Adolescente")
        else:
            print("Niño")
    else:
        if edad >=18 and edad < 60:
            print("Eres un adulto")
        else:   
            print("Eres un adulto mayor")

# Llamando a la Función
# edad = int(input("Ingrese su edad:"))
clasificar_edad(5)


# Usuarios SENA Sofia Plus

aprendices_ficha_3321349 = ["Felipe", "Andres", "Sofia", "Camilo", "Valentina", "Daniela", "Sebastian", "Maria" ]
aprendices_ficha_2993648 = ["Felipe", "Juan", "Pedro", "Ana", "Lucia", "Miguel", "Elena", "Diego", "Isabella" ]

# Funcion para mostrar los aprendices de una ficha
def mostrar_aprendices(ficha):
    print(f"Los aprendices de la ficha {ficha} son:")
    for aprendiz in ficha:
        print(aprendiz)

mostrar_aprendices(aprendices_ficha_3321349)
mostrar_aprendices(aprendices_ficha_2993648)


# Funcion para agregar un nuevo aprendiz a la ficha

def agregar_aprendiz(ficha, aprendiz):
    ficha.append(aprendiz)
    print(f"El aprendiz {aprendiz} ha sido agregado a la ficha")

# nuevo_aprendiz = input("Ingrese el nombre del nuevo aprendiz: ")
# agregar_aprendiz(aprendices_ficha_3321349, nuevo_aprendiz)

agregar_aprendiz(aprendices_ficha_2993648, "Marcelino")

print(aprendices_ficha_3321349)


# Funcion para Modificar el nombre de un aprendiz en la ficha

def modificar_aprendiz(ficha, aprendiz_viejo, aprendiz_nuevo):
    if aprendiz_viejo in ficha: # Busqueda TRUE
        indice = ficha.index(aprendiz_viejo) #Busqueda del Elemento en la Lista por el nombre para saber el Indice
        ficha[indice] = aprendiz_nuevo
        print(f"El nombre del aprendiz ha sido modificado a {aprendiz_nuevo}")
    else:
        print(f"El aprendiz {aprendiz_viejo} no se encuentra en la ficha")

modificar_aprendiz(aprendices_ficha_2993648,"Pedro", "Goku")
mostrar_aprendices(aprendices_ficha_2993648)


# Eliminar un aprendiz de la Ficha

def eliminar_aprendiz(ficha, aprendiz_borrado):
    if aprendiz_borrado in ficha:
        ficha.remove(aprendiz_borrado) 
        print(f"El aprendiz {aprendiz_borrado} ha sido eliminado de la Ficha {ficha}")
    else:
        print(f"El aprendiz {aprendiz_borrado} no se encuentra en la ficha {ficha}")

eliminar_aprendiz(aprendices_ficha_3321349, "Felipe")
print("Hello World")

# Tipo de escritura de variables
camelCase = "SENA"
aprendizSena = "SENA"

PascalCase = "SENA"
AprendizSena = "SENA"

snake_case = "SENA" #Este es el metodo de escritura
aprendiz_sena = "SENA"


# Tipos de variables
nombre = "Felipe"
apellido = "Sandoval"
edad = 32
altura = 1.80
activo = True
correo = "afsandoval@sena.edu.co"
telefono = "3214815173"
cedula = 123445564

# Casteo: Conversion de tipos de datos
telefono_int = int(telefono)
edad_float = float(edad)
altura_int = int(altura)
cedula_str = str(cedula)

# Imprimir el tipo de dato y el valor de cada variable
print(type(nombre), nombre)
print(type(apellido), apellido)
print(type(edad), edad)
print(type(altura), altura)
print(type(activo), activo)
print(type(correo), correo)
print(type(telefono), telefono)
print(type(telefono_int), telefono_int)
print(type(edad_float), edad_float)
print(type(altura_int), altura_int)
print(type(cedula_str), cedula_str)


# Este es un comentario de una sola linea

"""
Este es un comentario de varias lineas
que se utiliza para explicar el codigo de manera mas detallada
y se puede utilizar para documentar funciones, clases o modulos
"""

# Indentación en Python
if 5 > 2:
    print("5 es mayor que 2")
else:
    print("5 no es mayor que 2")

#Inputs
nombre_completo = input("Ingrese su nombre completo: ")
print(nombre_completo)

edad = int(input("Ingrese su edad: "))
print(type(edad), edad)

print("Hola " + nombre_completo + ", tienes " + str(edad) + " años.")

# Impresion con formato f-string
# print(f"Esta es una variable: {variable}")
print(f"Hola {nombre_completo}, tienes {edad} años.")



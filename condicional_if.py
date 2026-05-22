# Condicional IF/ELIF/ELSE

if True:
    print("La primera condición es verdadera")
elif False:
    print("La segunda condición es verdadera en ELIF")
elif True:
    print("La tercera condición es verdadera en ELIF")
else:
    print("La condición es falsa")


# Ejercicio: Clasificacion de Edad

edad = 70

if edad < 18:
    print("Eres un menor de edad")
elif edad >= 18 and edad < 65:
    print("Eres un adulto")
else:
    print("Eres un adulto mayor")


# Ejercicio: Clasificacion de Edad IF anidado

edad = int(input("Ingrese su Edad para ser Clasificada: "))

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

# Operador Ternario

numero = 4

if numero % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")

print("El número es par" if numero % 2 == 0 else "El número es impar")
    











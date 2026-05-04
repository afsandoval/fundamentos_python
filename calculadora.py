# Operadores Aritmeticos: Calculadora básica

valor_1 = float(input("Ingrese un número: "))
valor_2 = float(input("Ingrese otro número: "))
tipo_operacion = int(input("Ingrese el numero de la operación a realizar: "
                "(1. suma, " \
                "2. resta, " \
                "3. multiplicación, " \
                "4. división): "))
if tipo_operacion == 1:
    suma = valor_1 + valor_2
    print(f"La Suma entre {valor_1} y {valor_2} es: {suma}")
elif tipo_operacion == 2:
    resta = valor_1 - valor_2
    print(f"La Resta entre {valor_1} y {valor_2} es: {resta}")
elif tipo_operacion == 3:
    multiplicacion = valor_1 * valor_2
    print(f"La Multiplicación entre {valor_1} y {valor_2} es: {multiplicacion}")        
elif tipo_operacion == 4:
    if valor_2 != 0:
        resultado = valor_1 / valor_2
        print(f"La división de {valor_1} entre {valor_2} es: {resultado}")
    else:
        print("Error: No se puede dividir por cero.")
else:    
    print("Opción no válida.")

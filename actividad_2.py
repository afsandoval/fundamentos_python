# ============================================================
#  ACTIVIDAD 2: Calculadora de Notas
#  Tema: Operadores y Expresiones
#  Programa: ADSO - SENA
# ============================================================

# -----------------------------------------------------------
# PASO 1: Solicitar las tres calificaciones al usuario
# Usamos float() para convertir el texto que devuelve input()
# a un número decimal, ya que las notas pueden tener decimales.
# -----------------------------------------------------------
print("=" * 45)
print("       CALCULADORA DE NOTAS - SENA ADSO")
print("=" * 45)

nota1 = float(input("\nIngresa la calificación del Parcial 1: "))
nota2 = float(input("Ingresa la calificación del Parcial 2: "))
nota3 = float(input("Ingresa la calificación del Parcial 3: "))

# -----------------------------------------------------------
# PASO 2: Calcular el promedio
# Suma las tres notas y divide entre 3.
# round() redondea el resultado a 2 decimales.
# -----------------------------------------------------------
promedio = (nota1 + nota2 + nota3) / 3
promedio_redondeado = round(promedio, 2)

# -----------------------------------------------------------
# PASO 3: Calcular cuántos puntos le faltan para llegar a 5.0
# Si el promedio ya es 5.0 o más, los puntos faltantes son 0.
# Usamos max() para evitar mostrar un número negativo.
# -----------------------------------------------------------
NOTA_MAXIMA = 5.0
puntos_faltantes = round(max(0, NOTA_MAXIMA - promedio), 2)

# -----------------------------------------------------------
# PASO 4: Determinar si el estudiante aprueba
# El operador >= devuelve True o False (valor booleano).
# La nota mínima para aprobar en el SENA es 3.0.
# -----------------------------------------------------------
NOTA_MINIMA_APROBACION = 3.0
aprueba = promedio >= NOTA_MINIMA_APROBACION

# -----------------------------------------------------------
# PASO 5: Mostrar todos los resultados con formato legible
# Usamos f-strings para combinar texto y variables de forma
# clara. El :.2f dentro del f-string formatea el número
# mostrando exactamente 2 cifras decimales.
# -----------------------------------------------------------
print("\n" + "=" * 45)
print("              REPORTE DE NOTAS")
print("=" * 45)
print(f"  Parcial 1:          {nota1:.2f}")
print(f"  Parcial 2:          {nota2:.2f}")
print(f"  Parcial 3:          {nota3:.2f}")
print("-" * 45)
print(f"  Promedio:           {promedio_redondeado:.2f}")
print(f"  Puntos para 5.0:    {puntos_faltantes:.2f}")
print("-" * 45)

# Mostramos el resultado de aprobación con un mensaje claro
if aprueba:
    print(f"  Estado:             ✅ APROBADO")
else:
    print(f"  Estado:             ❌ NO APROBADO")

print("=" * 45)
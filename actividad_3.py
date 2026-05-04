# ============================================================
#  ACTIVIDAD 3: Clasificador de IMC
#  Tema: Estructuras de Control Condicional (if / elif / else)
#  Programa: ADSO - SENA
# ============================================================

print("=" * 48)
print("     CLASIFICADOR DE ÍNDICE DE MASA CORPORAL")
print("=" * 48)

# -----------------------------------------------------------
# PASO 1: Solicitar los datos al usuario
# Convertimos directamente a float porque el peso y la
# estatura son medidas continuas que pueden tener decimales.
# Ej: 68.5 kg, 1.72 m
# -----------------------------------------------------------
peso    = float(input("\nIngresa tu peso en kilogramos (ej: 68.5): "))
estatura = float(input("Ingresa tu estatura en metros  (ej: 1.72): "))

# -----------------------------------------------------------
# BONUS: Validar que los valores sean positivos
#
# ¿Por qué validar? Porque un peso de -5 kg o una estatura
# de 0 metros son físicamente imposibles y producirían un
# resultado sin sentido (o incluso un ZeroDivisionError).
#
# Usamos el operador lógico "or": si CUALQUIERA de las dos
# condiciones es verdadera, los datos no son válidos.
# -----------------------------------------------------------
if peso <= 0 or estatura <= 0:
    print("\n⚠️  Error: el peso y la estatura deben ser")
    print("    valores positivos mayores que cero.")
    print("    Por favor, reinicia el programa e intenta de nuevo.")

else:
    # -------------------------------------------------------
    # PASO 2: Calcular el IMC
    #
    # La fórmula es: IMC = peso / (estatura ** 2)
    # El operador ** eleva a una potencia, así que:
    # estatura ** 2  es lo mismo que  estatura × estatura
    #
    # Ejemplo: peso=70, estatura=1.75
    # IMC = 70 / (1.75 ** 2) = 70 / 3.0625 ≈ 22.86
    # -------------------------------------------------------
    imc = peso / (estatura ** 2)

    # -------------------------------------------------------
    # PASO 3: Clasificar el resultado con if / elif / else
    #
    # Es crucial entender el ORDEN de las condiciones:
    # Python evalúa de arriba hacia abajo y se detiene en
    # la primera que sea verdadera. Por eso ponemos los
    # rangos en orden ascendente, de menor a mayor.
    #
    # Si imc = 27, la primera condición (< 18.5) es False,
    # la segunda (< 25.0) también es False, y la tercera
    # (< 30.0) es True → entra en "Sobrepeso". ✓
    # -------------------------------------------------------
    if imc < 18.5:
        clasificacion = "Bajo peso"
        consejo = "Se recomienda consultar un médico o nutricionista."
        icono = "🔵"
    elif imc < 25.0:                  # Implícitamente: >= 18.5 y < 25.0
        clasificacion = "Normal"
        consejo = "¡Excelente! Mantén tus hábitos saludables."
        icono = "🟢"
    elif imc < 30.0:                  # Implícitamente: >= 25.0 y < 30.0
        clasificacion = "Sobrepeso"
        consejo = "Se sugiere mejorar la dieta e incrementar la actividad física."
        icono = "🟡"
    else:                             # Implícitamente: >= 30.0
        clasificacion = "Obesidad"
        consejo = "Es importante consultar a un profesional de la salud."
        icono = "🔴"

    # -------------------------------------------------------
    # PASO 4: Mostrar los resultados con formato legible
    # Usamos f-strings y :.2f para mostrar solo 2 decimales.
    # -------------------------------------------------------
    print("\n" + "=" * 48)
    print("                  RESULTADO")
    print("=" * 48)
    print(f"  Peso ingresado:   {peso:.1f} kg")
    print(f"  Estatura:         {estatura:.2f} m")
    print(f"  IMC calculado:    {imc:.2f}")
    print("-" * 48)
    print(f"  Clasificación:    {icono}  {clasificacion}")
    print(f"  Consejo:          {consejo}")
    print("=" * 48)
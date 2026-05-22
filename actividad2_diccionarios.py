
#  ACTIVIDAD: Sistema de Registro de Aprendices

# ─────────────────────────────────────────────────────────────
# PASO 1: Construir el diccionario principal con datos iniciales
# ─────────────────────────────────────────────────────────────


grupo = {
    123456: {
        "nombre": "Ana Torres",
        "edad"  : 20,
        "notas" : [4.5, 3.8, 4.2, 5.0],   # 4 notas parciales
        "ciudad": "Bogotá",
    },
    234567: {
        "nombre": "Luis García",
        "edad"  : 22,
        "notas" : [3.1, 2.8, 3.5, 3.0],
        "ciudad": "Tunja",
    },
    345678: {
        "nombre": "Marta Rojas",
        "edad"  : 21,
        "notas" : [4.8, 4.6, 5.0, 4.9],
        "ciudad": "Medellín",
    },
    456789: {
        "nombre": "Carlos Díaz",
        "edad"  : 23,
        "notas" : [2.5, 3.0, 2.8, 3.2],
        "ciudad": "Cali",
    },
}


# ─────────────────────────────────────────────────────────────
# PASO 2: Función para calcular el promedio
# ─────────────────────────────────────────────────────────────


def calcular_promedio(notas):
    return round(sum(notas) / len(notas), 2)


# ─────────────────────────────────────────────────────────────
# PASO 3: Imprimir el reporte del grupo usando .items()
# ─────────────────────────────────────────────────────────────

# Accedemos a los campos del diccionario interno con datos["campo"].

print("=" * 60)
print("         📋 REPORTE DEL GRUPO ADSO")
print("=" * 60)

for ficha, datos in grupo.items():

    # Calculamos el promedio llamando a nuestra función
    promedio = calcular_promedio(datos["notas"])

    # El operador ternario en una línea decide el estado:
    # "APROBADO" si promedio >= 3.0, de lo contrario "REPROBADO"
    estado = "✅ APROBADO" if promedio >= 3.0 else "❌ REPROBADO"

    # Imprimimos la información del aprendiz con formato alineado.
    # El :<15 en el f-string alinea el texto a la izquierda
    # ocupando 15 caracteres, lo que hace la tabla más legible.
    print(f"\n  Ficha   : {ficha}")
    print(f"  Nombre  : {datos['nombre']:<15}")
    print(f"  Edad    : {datos['edad']} años")
    print(f"  Ciudad  : {datos['ciudad']}")
    print(f"  Notas   : {datos['notas']}")
    print(f"  Promedio: {promedio:.2f}   →   {estado}")
    print("  " + "-" * 50)

print("=" * 60)


# ─────────────────────────────────────────────────────────────
# PASO 4A: Agregar un nuevo aprendiz al diccionario
# ─────────────────────────────────────────────────────────────
#
# Agregar una nueva clave a un diccionario es tan simple como
# una asignación: grupo[nueva_ficha] = nuevo_valor.
# Si la clave ya existe, la sobreescribe. Si no existe, la crea.
# Aquí usamos una ficha nueva (567890) que no estaba antes.

nueva_ficha = 567890
grupo[nueva_ficha] = {
    "nombre": "Sofía Pérez",
    "edad"  : 19,
    "notas" : [4.0, 4.3, 4.1, 3.9],
    "ciudad": "Barranquilla",
}

print(f"\n✅ Nuevo aprendiz registrado: {grupo[nueva_ficha]['nombre']}")
print(f"   Ficha asignada: {nueva_ficha}")


# ─────────────────────────────────────────────────────────────
# PASO 4B: Actualizar un campo de un aprendiz existente
# ─────────────────────────────────────────────────────────────
#
# Accedemos al diccionario anidado con dos pares de corchetes:
#   grupo[ficha]['ciudad']
#      ↑            ↑
#   1er nivel    2do nivel (diccionario interno)
#
# Es exactamente como acceder a una celda de una tabla:
# primero seleccionas la fila (ficha) y luego la columna ('ciudad').

ficha_a_actualizar = 234567   # Luis García
ciudad_nueva       = "Bogotá"

grupo[ficha_a_actualizar]["ciudad"] = ciudad_nueva

print(f"\n✏️  Ciudad de '{grupo[ficha_a_actualizar]['nombre']}' "
      f"actualizada a: {ciudad_nueva}")


# ─────────────────────────────────────────────────────────────
# PASO 5 (BONUS): Listar aprendices ordenados por promedio
# ─────────────────────────────────────────────────────────────
#
# Este es el paso más avanzado y merece una explicación cuidadosa.
#
# sorted() recibe tres argumentos:
#   1. El iterable: grupo.items() → todos los pares (ficha, datos)
#   2. key=  : una función que le dice A QUÉ VALOR comparar
#              para ordenar. Usamos lambda para definirla en una línea.
#   3. reverse=True: de mayor a menor (descendente)
#
# La función lambda:
#   lambda par: calcular_promedio(par[1]["notas"])
#      ↑                          ↑
#   cada (ficha, datos)         par[1] es el diccionario interno
#
# En otras palabras: "ordena los pares por el promedio de las
# notas del diccionario interno de cada aprendiz".
#
# sorted() NO modifica el diccionario original; retorna una
# nueva lista de tuplas ordenadas: [(ficha, datos), (ficha, datos), ...]

print("\n" + "=" * 60)
print("   🏆 RANKING: Aprendices ordenados por promedio")
print("=" * 60)

aprendices_ordenados = sorted(
    grupo.items(),                                   # pares (ficha, datos)
    key=lambda par: calcular_promedio(par[1]["notas"]),  # comparar por promedio
    reverse=True                                     # mayor a menor
)

# El resultado es una lista de tuplas, así que usamos
# desempaquetado para separar ficha y datos en el for.
for posicion, (ficha, datos) in enumerate(aprendices_ordenados, start=1):
    promedio = calcular_promedio(datos["notas"])
    medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
    # .get(posicion, "  ") retorna la medalla si existe, o espacios si no
    medalla  = medallas.get(posicion, "  ")
    print(f"  {medalla} {posicion}°  {datos['nombre']:<15} → Promedio: {promedio:.2f}")

print("=" * 60)
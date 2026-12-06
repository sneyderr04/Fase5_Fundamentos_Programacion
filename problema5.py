
# Universidad Nacional Abierta y a Distancia - UNAD
# Fundamentos de Programacion
# Fase 5 - Evaluacion Final POA
# Estudiante: Jair Sneyder Castro Gutierrez
# Grupo: 213022_340
# Problema 5: Horas semanales trabajadas

# Matriz de recursos y horas trabajadas
recursos = [
    ["Carlos", 8, 8, 9, 8, 9],
    ["María", 8, 8, 8, 8, 8],
    ["Andrés", 7, 8, 7, 8, 7],
    ["Laura", 9, 9, 8, 9, 8]
]

# Funcion para calcular y clasificar la jornada
def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion

# Presentacion del informe
print("INFORME DE HORAS SEMANALES")

# Recorrido de la matriz
for recurso in recursos:
    nombre = recurso[0]
    total, clasificacion = calcular_jornada(recurso[1:])
    print(f"{nombre}: {total} horas - {clasificacion}")

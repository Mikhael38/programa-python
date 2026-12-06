# ------------------------------------------------------------
# Nombre del estudiante: Michael Stevens Casallas Castillo
# Grupo: 213022_962
# Programa: Ingenieria en Inteligencia Artificial y Ciencia de Datos
# Fase 5 - Evaluacion Final POA - Problema 5
# Horas trabajadas y clasificacion de la jornada laboral
# ------------------------------------------------------------

LIMITE_HORAS = 40  # Mas de 40 horas a la semana es sobretiempo

# Matriz: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
equipo = [
    ["Ana",   8, 9, 8, 10, 7],
    ["Luis",  9, 9, 9,  9, 9],
    ["Marta", 8, 8, 8,  8, 8],
    ["Pedro", 7, 8, 8,  7, 6]
]

def calcular_jornada(fila):
    """Suma las horas de la semana de un recurso y clasifica su jornada.

    Recibe: una fila de la matriz [nombre, lunes, ..., viernes].
    Retorna: el total de horas y la clasificacion de la jornada.
    """
    total = 0
    for dia in range(1, 6):          # posiciones 1 a 5 (lunes a viernes)
        total = total + fila[dia]

    if total > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total, clasificacion

print("=== Informe semanal de horas trabajadas ===")
for fila in equipo:
    nombre = fila[0]
    total, clasificacion = calcular_jornada(fila)
    print(f"{nombre}: {total} horas - {clasificacion}")
    
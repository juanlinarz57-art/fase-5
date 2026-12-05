# Nombre del estudiante: JUAN GILBERTO LINARES RUBIO
# Grupo: 213022_699
# Programa: Ingenieria en inteligencia artificial
# Codigo fuente: Autoria propia
def procesar_horas_semanales(matriz_horas):
    resultados = []
    for fila in matriz_horas:
        nombre = fila[0]
        horas_dias = fila[1:] # lunes a viernes
        total_horas = sum(horas_dias)
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"
        resultados.append((nombre, total_horas, clasificacion))
    return resultados
def mostrar_reporte(resultados):
    print("=== REPORTE SEMANAL DE HORAS ===")
    for nombre, total_horas, clasificacion in resultados:
        print(f"Recurso: {nombre} | Total horas: {total_horas} | Jornada: {clasificacion}")
# Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_equipo = [
    ["Ana", 8, 8, 8, 8, 8], # 40 -> Horario estándar
    ["Carlos", 9, 9, 8, 9, 8], # 43 -> Sobretiempo
    ["Lucía", 8, 7.5, 8, 8, 7], # 38.5 -> Horario estándar
    ["Mateo", 10, 8, 9, 8, 6] # 41 -> Sobretiempo
]
reporte = procesar_horas_semanales(matriz_equipo)
mostrar_reporte(reporte)

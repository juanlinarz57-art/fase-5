# Nombre del estudiante: JUAN GILBERTO LINARES RUBIO
# Grupo: 213022_699
# Programa: Ingenieria en inteligencia artificial
# Codigo fuente: Autoria propia
def registrar_y_procesar():
    resultados = []
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    print("--- Registro de Horas Semanales ---")
    for i in range(4): # Para 4 empleados/trabajadores
        print(f"\nIngrese los datos del empleado {i+1}:")
        nombre = input("Nombre del empleado: ")
        horas_dias = []
        for dia in dias:
            while True:
                try:
                    horas = float(
                        input(f"Horas trabajadas el {dia}: ")
                    )
                    horas_dias.append(horas)
                    break
                except ValueError:
                    print("Por favor, ingresa un número válido.")
        total_horas = sum(horas_dias)
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        elif total_horas < 30:
            clasificacion = "Bajo tiempo"   
        else:
            clasificacion = "Horario estándar"
        resultados.append((nombre, total_horas, clasificacion))
    print("\n" + "=" * 30)
    print("=== REPORTE FINAL DE HORAS ===")
    for nombre, total, clasificacion in resultados:
        print(
            f"Empleado: {nombre} | Total horas: {total} | Jornada:"
            f" {clasificacion}"
        )
registrar_y_procesar()
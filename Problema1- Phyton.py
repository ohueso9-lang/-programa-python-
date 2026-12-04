# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion (213022)
# Fase 5 - Evaluacion Final POA - Problema 1
# Autor: Oscar Hernan Hueso Delgado


def clasificar_compromiso(duracion_seg, num_clics):
    if duracion_seg > 180 and num_clics > 8:
        return "Alto"
    elif duracion_seg < 60 or num_clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe_sesiones(sesiones):
    print("\n--- INFORME DE NIVEL DE COMPROMISO POR SESION ---")
    print("ID del Cliente | Clasificacion")
    print("-" * 35)

    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(id_cliente, "|", clasificacion)


def main():
    matriz_sesiones = [
        ["CLI-001", 240, 12],
        ["CLI-002", 45, 6],
        ["CLI-003", 150, 5],
        ["CLI-004", 210, 2],
        ["CLI-005", 300, 10],
        ["CLI-006", 90, 4]
    ]

    mostrar_informe_sesiones(matriz_sesiones)


main()
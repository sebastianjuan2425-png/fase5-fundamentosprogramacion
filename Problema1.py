# Universidad Nacional Abierta y a Distancia - UNAD
# Fundamentos de Programacion - 213022
# Fase 5 - Evaluacion Final POA
# Problema 1: Clasificacion del compromiso de clientes
# Estudiante: Juan Sebastian Alvarez Benitez


# Funcion para clasificar el compromiso de una sesion
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Funcion para generar el informe de resultados
def generar_informe(sesiones):

    print("=" * 45)
    print("INFORME DE COMPROMISO DE CLIENTES")
    print("=" * 45)
    print("ID del cliente\tNivel de compromiso")
    print("-" * 45)

    # Recorrer cada fila de la matriz
    for sesion in sesiones:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        # Llamar a la funcion de clasificacion
        compromiso = clasificar_compromiso(duracion, clics)

        # Mostrar los resultados
        print(f"{id_cliente}\t\t{compromiso}")

    print("=" * 45)
    print("Total de sesiones analizadas:", len(sesiones))


# Matriz de datos iniciales
# ID del cliente, duracion en segundos, numero de clics

sesiones = [
    [101, 240, 12],
    [102, 45, 6],
    [103, 120, 5],
    [104, 200, 2],
    [105, 180, 8],
    [106, 60, 3],
    [107, 181, 9],
    [108, 220, 8],
    [109, 59, 10],
    [110, 180, 10]
]

# Ejecutar el programa
generar_informe(sesiones)
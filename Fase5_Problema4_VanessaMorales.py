# Problema 4 - Catalogo de una videoteca digital
# Nombre: Vanessa Morales Rios
# Grupo: 213022_929
# Programa: Ingenieria de Telecomunicaciones
# Codigo fuente: autoria propia

# Matriz que contiene:
# [Titulo, anio de lanzamiento, calificacion, genero]
CATALOGO = [
    ["Codigo Alfa", 2024, 8.5, "Ciencia ficcion"],
    ["Horizonte", 2021, 7.0, "Drama"],
    ["Ruta Final", 2023, 9.0, "Accion"],
    ["Memorias", 2018, 8.2, "Drama"],
    ["Conexion", 2025, 9.2, "Suspenso"],
    ["El Viaje", 2020, 6.8, "Aventura"],
    ["Ciudad Digital", 2022, 8.7, "Ciencia ficcion"]
]

# Criterios para evaluar los titulos
CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2022


def contar_titulos(catalogo, calificacion_minima, anio_limite):
    """Cuenta los titulos que cumplen los dos criterios establecidos."""

    contador = 0

    for titulo in catalogo:
        anio = titulo[1]
        calificacion = titulo[2]

        if (
            calificacion >= calificacion_minima
            and anio >= anio_limite
        ):
            contador += 1

    return contador


def mostrar_informe():
    """Muestra los criterios y el resultado final."""

    total_titulos = contar_titulos(
        CATALOGO,
        CALIFICACION_MINIMA,
        ANIO_LIMITE
    )

    print("INFORME DE LA VIDEOTECA DIGITAL")
    print("=" * 40)
    print(f"Calificacion minima: {CALIFICACION_MINIMA}")
    print(f"Anio limite: {ANIO_LIMITE}")
    print(
        "Cantidad de titulos que cumplen "
        f"ambos criterios: {total_titulos}"
    )


mostrar_informe()
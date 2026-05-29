"""
Ejercicio 1 - Completar nombre de respaldo

Objetivo:
Crear una funcion que genere un nombre de respaldo con fecha y hora.

Instruccion:
Completa la funcion generar_nombre_respaldo.
"""

from datetime import datetime


def generar_nombre_respaldo(nombre_archivo_original: str) -> str:
    """
    Debe retornar un nombre como:
    respaldo_produccion_finca_2026-05-27_143000.csv
    """
    # TODO: separa el nombre base y la extension.
    if "." in nombre_archivo_original:
        nombre_base, extension = nombre_archivo_original.rsplit(".", 1)
    else:
        nombre_base = nombre_archivo_original
        extension = "csv"

    # TODO: crea una marca de tiempo usando datetime.now().strftime(...).
    marca_tiempo = datetime.now().strftime("%Y-%m-%d_%H%M%S")

    # TODO: retorna el nuevo nombre.
    return f"respaldo_{nombre_base}_{marca_tiempo}.{extension}"


if __name__ == "__main__":
    resultado = generar_nombre_respaldo("produccion_finca.csv")
    print(resultado)
"""
Ejercicio 3 - Crear un reporte simple

Objetivo:
Crear un archivo de texto con un resumen de produccion.
"""

from pathlib import Path


def crear_reporte_simple(total_leche: float, promedio_leche: float, ruta_salida: str) -> None:
    # TODO: crea un texto que incluya titulo, total y promedio.
    texto_reporte = (
        "========================================\n"
        "       REPORTE SIMPLE DE PRODUCCIÓN     \n"
        "========================================\n"
        f"Total leche: {total_leche} unidades\n"
        f"Promedio leche: {promedio_leche} unidades\n"
        "----------------------------------------\n"
    )

    # TODO: guarda el texto en la ruta indicada usando Path(...).write_text(...).
    Path(ruta_salida).write_text(texto_reporte, encoding="utf-8")


if __name__ == "__main__":
    crear_reporte_simple(164, 23.42, "reporte_prueba.txt")
    print("Reporte simple creado.")
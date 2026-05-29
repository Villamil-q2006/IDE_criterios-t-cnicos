"""
Ejercicio 2 - Validar datos de produccion

Objetivo:
Crear una funcion que revise si una cantidad es valida.

Reglas:
1. No puede estar vacia.
2. Debe ser numerica.
3. No puede ser negativa.
"""


def validar_cantidad(valor: str) -> bool:
    # TODO: si el valor esta vacio, retorna False.
    if not valor or valor.strip() == "":
        return False

    # TODO: intenta convertir el valor a float.
    try:
        cantidad = float(valor)
    # TODO: si no se puede convertir, retorna False.
    except ValueError:
        return False

    # TODO: si la cantidad es negativa, retorna False.
    if cantidad < 0:
        return False

    # TODO: si todo esta bien, retorna True.
    return True


if __name__ == "__main__":
    pruebas = ["20", "0", "-5", "", "abc", "13.5"]
    for prueba in pruebas:
        print(prueba, "=>", validar_cantidad(prueba))
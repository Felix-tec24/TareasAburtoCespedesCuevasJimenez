"Tarea 1: Github, Pytest y Flake8"

""" Este archivo contiene dos funciones: operation_selector y calculo_promedio.
El método operation_selector recibe dos números enteros (num1 y num2) y un
operador (op). Según el operador, realiza una suma, resta, multiplicación o
AND lógica. Además, valida que los dos números sean enteros, que el operador
sea de tipo string y que corresponda a una de las cuatro opciones permitidas
(+, -, *, &). En caso de incumplir alguna validación, devuelve un código de
error único y None como resultado. Siempre retorna dos valores: el código de
éxito o error y el resultado de la operación.

El método calculo_promedio recibe una lista de valores y calcula el
promedio de sus elementos. Debe verificar que los valores sean
numéricos, ya sean positivos, negativos o decimales, y que la lista no
contenga más de 10 elementos. Si alguna validación no se cumple, devuelve un
código de error único y None como resultado. Siempre retorna dos valores:
el código de éxito o error y el resultado del promedio, en ese orden.
"""


# Codigos de estado
EXITO = 0
ERROR_NUM_NO_ENTERO = -50
ERROR_OP_NO_STRING = -60
ERROR_OP_INVALIDA = -70
ERROR_ELEMENTO_NO_NUMERO = -80
ERROR_LISTA_MUY_LARGA = -90

# Operaciones permitidas
OPERACIONES_VALIDAS = ("+", "-", "*", "&")


def es_entero(valor):
    """Indica si un valor es un numero entero.

    Parametros:
        valor: cualquier valor a revisar.
    Retorna:
        True si es int y no es bool, False en caso contrario.
    """
    # En Python bool es subclase de int, por eso se excluye
    # explicitamente (True seria tomado como 1).
    return isinstance(valor, int) and not isinstance(valor, bool)


def es_numero(valor):
    """Indica si un valor es un numero (entero o decimal).

    Parametros:
        valor: cualquier valor a revisar.
    Retorna:
        True si es int o float y no es bool, False en caso contrario.
    """
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def operation_selector(num1, num2, op):
    """Aplica una operacion entre dos enteros segun el caracter op.

    Parametros:
        num1 (int): primer operando.
        num2 (int): segundo operando.
        op (str): operacion a aplicar: "+", "-", "*" o "&" (and logico).
    Retorna:
        tupla (codigo, resultado):
            (0, resultado) en caso de exito.
            (-50, None) si num1 o num2 no son enteros.
            (-60, None) si op no es string.
            (-70, None) si op es string pero no es una opcion valida.
    """
    # Validacion de los operandos
    if not es_entero(num1) or not es_entero(num2):
        return ERROR_NUM_NO_ENTERO, None

    # Validacion del tipo del operador
    if not isinstance(op, str):
        return ERROR_OP_NO_STRING, None

    # Validacion del valor del operador
    if op not in OPERACIONES_VALIDAS:
        return ERROR_OP_INVALIDA, None

    # Se aplica la operacion segun el caracter recibido
    if op == "+":
        resultado = num1 + num2
    elif op == "-":
        resultado = num1 - num2
    elif op == "*":
        resultado = num1 * num2
    else:
        resultado = num1 & num2

    return EXITO, resultado


def calculo_promedio(lista_valores):
    """Calcula el promedio de los valores de una lista.

    Parametros:
        lista_valores (list): lista de numeros (positivos, negativos,
            decimales) con un maximo de 10 elementos.
    Retorna:
        tupla (codigo, resultado):
            (0, promedio) en caso de exito.
            (-80, None) si algun elemento no es un numero.
            (-90, None) si la lista tiene mas de 10 elementos.
    """
    # Validacion de que todos los elementos sean numeros
    for valor in lista_valores:
        if not es_numero(valor):
            return ERROR_ELEMENTO_NO_NUMERO, None

    # Validacion del tamano de la lista
    if len(lista_valores) > 10:
        return ERROR_LISTA_MUY_LARGA, None

    # Promedio = suma de los valores entre la cantidad de valores
    promedio = sum(lista_valores) / len(lista_valores)
    return EXITO, promedio


#!/bin/python3

import os


def largestRectangle(h):
    # Pila que almacena los indices de los edificios.
    stack = []

    # Almacena el area maxima encontrada.
    max_area = 0

    # Cantidad de edificios.
    n = len(h)

    # Recorremos los edificios y una posicion adicional.
    for i in range(n + 1):

        # Usamos una altura auxiliar de 0 al finalizar.
        height = h[i] if i < n else 0

        # Procesamos los edificios de mayor altura.
        while stack and h[stack[-1]] > height:

            # Extraemos el indice del edificio.
            j = stack.pop()

            # Determinamos el limite izquierdo.
            left = stack[-1] if stack else -1

            # Calculamos el ancho del rectangulo.
            width = i - left - 1

            # Calculamos el area del rectangulo.
            area = h[j] * width

            # Actualizamos el area maxima.
            max_area = max(max_area, area)

        # Agregamos el indice actual a la pila.
        if i < n:
            stack.append(i)

    # Retornamos el area maxima encontrada.
    return max_area


if __name__ == '__main__':
    # Abrimos el archivo de salida.
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    # Leemos la cantidad de edificios.
    n = int(input().strip())

    # Leemos las alturas de los edificios.
    h = list(map(int, input().rstrip().split()))

    # Ejecutamos el algoritmo.
    result = largestRectangle(h)

    # Escribimos el resultado.
    fptr.write(str(result) + '\n')

    # Cerramos el archivo de salida.
    fptr.close()

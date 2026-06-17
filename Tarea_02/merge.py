import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]


def merge_sort(arr):
    if len(arr) > 1:
        mitad = len(arr) // 2
        izquierda = arr[:mitad]
        derecha = arr[mitad:]

        merge_sort(izquierda)
        merge_sort(derecha)

        i = j = k = 0

        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                arr[k] = izquierda[i]
                i += 1
            else:
                arr[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            arr[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            arr[k] = derecha[j]
            j += 1
            k += 1


merge_sort(arreglo)

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Merge sort')

with open("salidaMergeSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')

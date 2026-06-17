import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]


def quick(arr, inicio, fin):
    if inicio < fin:
        pi = particion(arr, inicio, fin)
        quick(arr, inicio, pi - 1)
        quick(arr, pi + 1, fin)


def particion(arr, inicio, fin):
    pivote = arr[fin]
    i = inicio - 1
    for j in range(inicio, fin):
        if arr[j] < pivote:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[fin] = arr[fin], arr[i + 1]
    return i + 1


quick(arreglo, 0, len(arreglo) - 1)

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Quick sort')

with open("salidaQuickSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')

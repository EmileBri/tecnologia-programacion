import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]


def heap(arr, n, i):
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2

    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heap(arr, n, largest)


n = len(arreglo)


for i in range(n // 2 - 1, -1, -1):
    heap(arreglo, n, i)


for i in range(n - 1, 0, -1):
    arreglo[0], arreglo[i] = arreglo[i], arreglo[0]
    heap(arreglo, i, 0)

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Heap sort')

with open("salidaHeapSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')

import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]

for i in range(len(arreglo) - 1):
    for j in range(len(arreglo) - 1 - i):
        if arreglo[j] > arreglo[j + 1]:
            auxiliar = arreglo[j]
            arreglo[j] = arreglo[j + 1]
            arreglo[j + 1] = auxiliar

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Bubble sort')

with open("salidaBubbleSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')






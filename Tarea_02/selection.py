import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]

for i in range(len(arreglo) - 1):
    minimo = i
    for j in range(i + 1, len(arreglo)):
        if arreglo[j] < arreglo[minimo]:
            minimo = j

    arreglo[i], arreglo[minimo] = arreglo[minimo], arreglo[i]

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Selection sort')

with open("salidaSelectionSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')

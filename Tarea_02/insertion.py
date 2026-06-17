import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]

for i in range(1, len(arreglo)):
    key = arreglo[i]
    j = i - 1

    while j >= 0 and arreglo[j] > key:
        arreglo[j+1] = arreglo[j]
        j -= 1
    arreglo[j+1] = key

fin = time.perf_counter()

tiempo_ejecucion = fin - inicio

print(f'El tiempo de ejecución es de: {tiempo_ejecucion} segundo(s)')
print(f'Insertion sort')

with open("salidaInsertionSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {tiempo_ejecucion} segundo(s)')

import random
import time

inicio = time.perf_counter()

arreglo = [random.randint(1, 10000) for _ in range(10000)]

gap = len(arreglo) // 2

while gap > 0:
    for i in range(gap, len(arreglo)):
        temp = arreglo[i]
        j = i
        while j >= gap and arreglo[j - gap] > temp:
            arreglo[j] = arreglo[j - gap]
            j -= gap
        arreglo[j] = temp
    gap //= 2

fin = time.perf_counter()

t = fin - inicio

print(f'El tiempo de ejecución es de: {t} segundo(s)')
print(f'Shell sort')

with open("salidaShellSort.txt", "w") as archivo:

    for numero in arreglo:
        archivo.write(str(numero) + "\n")
    archivo.write(
        f'\nEl tiempo de ejecución es de: {t} segundo(s)')

# Filtrar números impares de una lista

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
impares = list(filter(lambda x: x % 2 != 0, numeros))
print(impares)  
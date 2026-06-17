# Ordenar tuplas por el tercer elemento

tuplas = [(1, 2, 5), (4, 1, 3), (6, 3, 8), (2, 4, 1)]
ordenadas = sorted(tuplas, key=lambda x: x[2])
print(ordenadas)  
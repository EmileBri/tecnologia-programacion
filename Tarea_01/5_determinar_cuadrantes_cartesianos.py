X = [1, 9, -3, -2]
Y = [1, -2, -3, 2]

# Función para determinar el cuadrante
def determinar_cuadrante(par):
    x, y = par
    if x > 0 and y > 0:
        return 1
    elif x < 0 and y > 0:
        return 2
    elif x < 0 and y < 0:
        return 3
    elif x > 0 and y < 0:
        return 4

# Combinar las coordenadas y determinar cuadrantes
cuadrantes = list(map(determinar_cuadrante, zip(X, Y)))

print("X =", X)
print("Y =", Y)
print("Cuadrantes =", cuadrantes)
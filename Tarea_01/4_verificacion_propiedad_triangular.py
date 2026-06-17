lados = [3, 4, 5]

def validar(x, y, z):
    if x < y + z and y < x + z and z < x + y:
        return True
    else:
        return False

resultado = validar(lados[0], lados[1], lados[2])

print('Verdadero' if resultado else 'Falso')
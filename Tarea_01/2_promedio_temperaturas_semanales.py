temperaturas_max = [30, 32, 31, 28, 29, 33, 34]
temperaturas_min = [20, 22, 21, 19, 18, 23, 24]

# Calcular promedios diarios usando map y lambda
promedios_diarios = list(map(lambda max, min: (max + min) / 2, temperaturas_max, temperaturas_min))

# Calcular promedio semanal usando reduce
from functools import reduce
promedio_semanal = reduce(lambda x, y: x + y, promedios_diarios) / len(promedios_diarios)

# Filtrar temperaturas por arriba del promedio semanal
temperaturas_arriba_promedio = list(filter(lambda temp: temp > promedio_semanal, promedios_diarios))

print("Promedios diarios:", promedios_diarios)
print("Promedio semanal:", promedio_semanal)
print("Temperaturas por arriba del promedio semanal:", temperaturas_arriba_promedio)
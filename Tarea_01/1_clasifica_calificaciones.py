lista = [5.9, 6.7, 7.3, 0, 10, 8.0] 

def letra(s):
    if 0 <= s < 6.0:
        return 'NA'
    elif 6.0 <= s < 7.6:
        return 'S'
    elif 7.6 <= s < 8.6:
        return 'B'
    elif 8.6 <= s <= 10.0:
        return 'MB'
    else:
        return 'Error'
    
calificaciones = map(letra, lista)

print(list(calificaciones))
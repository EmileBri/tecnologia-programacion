# Extraer dominio de email

extraer_dominio = lambda email: email.split('@')[1]
print(extraer_dominio("usuario@ejemplo.com"))  
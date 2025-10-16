import random

# Longitud fija y pequeña para una contraseña débil
longitud = 4

# Usar solo letras minúsculas
caracteres = "abcdefghijklmnopqrstuvwxyz"

contrasena = "".join(random.choice(caracteres) for i in range(longitud))

print("La contraseña generada es: " + contrasena)
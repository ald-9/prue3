import string
import random

longitud = int(input("Ingrese el tamaño de la contraseña: "))

# Usar solo letras minúsculas y mayúsculas (o solo minúsculas para aún menos seguridad)
caracteres = string.ascii_letters  # O usa string.ascii_lowercase solo para letras minúsculas

contrasena = "".join(random.choice(caracteres) for i in range(longitud))

print("La contraseña generada es: " + contrasena)

import re

def puede_votar(edad):
    """Devuelve True si la edad es >= 18, False en caso contrario."""
    return edad >= 18

def es_palindromo(texto):
    """Devuelve True si el texto es palíndromo, ignorando espacios y mayúsculas."""
    limpio = texto.lower().replace(" ", "")
    return limpio == limpio[::-1]

def es_email_valido(email):
    """Devuelve True si el email tiene un formato básico válido."""
    patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(patron, email))
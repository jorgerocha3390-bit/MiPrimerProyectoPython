import math

def area_circulo(radio):
    """Devuelve el área de un círculo. Recibe el radio."""
    return math.pi * radio ** 2

def perimetro_circulo(radio):
    """Devuelve el perímetro de un círculo. Recibe el radio."""
    return 2 * math.pi * radio

def es_primo(n):
    """Devuelve True si n es primo, False en caso contrario."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Devuelve el factorial de n."""
    if n < 0:
        return "No existe factorial de negativos"
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
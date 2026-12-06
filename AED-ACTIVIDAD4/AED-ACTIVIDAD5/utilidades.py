# utilidades.py
# Módulo de utilidades con funciones de fechas, texto y validaciones
# Usa biblioteca estándar: datetime, calendar

from datetime import datetime, timedelta
import calendar

def fecha_semana_despues(fecha_str):
    """Recibe 'YYYY-MM-DD' y devuelve la fecha una semana después."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    nueva_fecha = fecha + timedelta(weeks=1)
    return nueva_fecha.strftime("%Y-%m-%d")

def fecha_mes_antes(fecha_str):
    """Recibe 'YYYY-MM-DD' y devuelve la fecha un mes antes."""
    fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
    anio = fecha.year
    mes = fecha.month - 1
    if mes == 0:
        mes = 12
        anio -= 1
    # Ajusta el día si el mes anterior tiene menos días (ej. 31 de marzo -> 28 de feb)
    ultimo_dia = calendar.monthrange(anio, mes)[1]
    dia = min(fecha.day, ultimo_dia)
    nueva_fecha = fecha.replace(year=anio, month=mes, day=dia)
    return nueva_fecha.strftime("%Y-%m-%d")

def comparar_cadenas(cad1, cad2):
    """
    Devuelve una tupla con 3 booleanos:
    (misma_longitud, son_iguales, son_iguales_sin_mayusculas)
    """
    misma_longitud = len(cad1) == len(cad2)
    son_iguales = cad1 == cad2
    iguales_ignorando_mayusculas = cad1.lower() == cad2.lower()
    return (misma_longitud, son_iguales, iguales_ignorando_mayusculas)

def contar_palabra(texto, palabra):
    """Cuenta cuántas veces aparece una palabra en un texto, ignorando mayúsculas."""
    texto_limpio = texto.lower().split()
    palabra_buscar = palabra.lower()
    # Limpia signos de puntuación básicos
    conteo = 0
    for p in texto_limpio:
        p_limpia = p.strip(".,;:!?()\"'")
        if p_limpia == palabra_buscar:
            conteo += 1
    return conteo

def nombre_mayusculas(nombre):
    """Convierte un nombre completo a mayúsculas."""
    return nombre.upper()
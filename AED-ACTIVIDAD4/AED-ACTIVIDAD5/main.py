# main.py
# Programa principal que usa el módulo utilidades
import utilidades

def main():
    print("=== PROGRAMA DE UTILIDADES ===")
    print("Escribe 'salir' en cualquier momento para terminar.\n")

    while True:
        # 1. Fecha
        fecha = input("Ingresa una fecha (YYYY-MM-DD) o 'salir': ")
        if fecha.lower() == "salir":
            break

        # 2. Dos cadenas
        cad1 = input("Ingresa la primera cadena: ")
        if cad1.lower() == "salir":
            break
        cad2 = input("Ingresa la segunda cadena: ")
        if cad2.lower() == "salir":
            break

        # 3. Texto y palabra a contar
        texto = input("Ingresa un texto: ")
        if texto.lower() == "salir":
            break
        palabra = input("¿Qué palabra quieres contar en el texto?: ")
        if palabra.lower() == "salir":
            break

        # 4. Nombre
        nombre = input("Ingresa tu nombre completo: ")
        if nombre.lower() == "salir":
            break

        # Llamar a las funciones
        try:
            semana_despues = utilidades.fecha_semana_despues(fecha)
            mes_antes = utilidades.fecha_mes_antes(fecha)
        except ValueError:
            print("\nError: La fecha debe tener formato YYYY-MM-DD, ejemplo: 2026-12-06")
            print("-" * 40)
            continue

        misma_long, iguales, iguales_sin_mayus = utilidades.comparar_cadenas(cad1, cad2)
        conteo = utilidades.contar_palabra(texto, palabra)
        nombre_mayus = utilidades.nombre_mayusculas(nombre)

        # Mostrar resultados formateados
        print("\n--- RESULTADOS ---")
        print(f"Fecha ingresada: {fecha}")
        print(f"Una semana después: {semana_despues}")
        print(f"Un mes antes: {mes_antes}")
        print()
        print(f"Cadenas: '{cad1}' y '{cad2}'")
        print(f"¿Tienen la misma longitud? {misma_long}")
        print(f"¿Son iguales? {iguales}")
        print(f"¿Son iguales ignorando mayúsculas? {iguales_sin_mayus}")
        print()
        print(f"La palabra '{palabra}' aparece {conteo} vez/veces en el texto.")
        print(f"Nombre en mayúsculas: {nombre_mayus}")
        print("-" * 40 + "\n")

    print("Programa finalizado. ¡Gracias!")

if __name__ == "__main__":
    main()
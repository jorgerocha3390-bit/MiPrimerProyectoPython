from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido

print("=== MATEMATICAS ===")
radio = float(input("Ingresa el radio: "))
print(f"Área: {area_circulo(radio):.2f}")
print(f"Perímetro: {perimetro_circulo(radio):.2f}")

n = int(input("Ingresa un número para primo y factorial: "))
print(f"¿Es primo? {es_primo(n)}")
print(f"Factorial: {factorial(n)}")

print("\n=== VALIDACIONES ===")
edad = int(input("Ingresa tu edad: "))
print(f"¿Puede votar? {puede_votar(edad)}")

texto = input("Ingresa un texto para palíndromo: ")
print(f"¿Es palíndromo? {es_palindromo(texto)}")

email = input("Ingresa tu email: ")
print(f"¿Email válido? {es_email_valido(email)}")
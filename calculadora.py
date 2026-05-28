import math

def menu():
    print("\n=== Calculadora Cientifica ===")
    print("Operaciones basicas:")
    print("  1. Suma")
    print("  2. Resta")
    print("  3. Multiplicacion")
    print("  4. Division")
    print("Operaciones cientificas:")
    print("  5. Potencia")
    print("  6. Raiz cuadrada")
    print("  7. Logaritmo base 10")
    print("  8. Logaritmo natural")
    print("  9. Seno")
    print(" 10. Coseno")
    print(" 11. Tangente")
    print(" 12. Valor absoluto")
    print(" 13. Factorial")
    print("  0. Salir")

def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Por favor ingresa un numero valido.")

def calculadora():
    while True:
        menu()
        opcion = input("\nElige una opcion: ")

        if opcion == "0":
            print("Hasta luego!")
            break

        elif opcion == "1":
            a = pedir_numero("Numero 1: ")
            b = pedir_numero("Numero 2: ")
            print(f"Resultado: {a + b}")

        elif opcion == "2":
            a = pedir_numero("Numero 1: ")
            b = pedir_numero("Numero 2: ")
            print(f"Resultado: {a - b}")

        elif opcion == "3":
            a = pedir_numero("Numero 1: ")
            b = pedir_numero("Numero 2: ")
            print(f"Resultado: {a * b}")

        elif opcion == "4":
            a = pedir_numero("Numero 1: ")
            b = pedir_numero("Numero 2: ")
            if b == 0:
                print("Error: no se puede dividir entre cero.")
            else:
                print(f"Resultado: {a / b}")

        elif opcion == "5":
            a = pedir_numero("Base: ")
            b = pedir_numero("Exponente: ")
            print(f"Resultado: {a ** b}")

        elif opcion == "6":
            a = pedir_numero("Numero: ")
            if a < 0:
                print("Error: no se puede calcular la raiz de un numero negativo.")
            else:
                print(f"Resultado: {math.sqrt(a)}")

        elif opcion == "7":
            a = pedir_numero("Numero: ")
            if a <= 0:
                print("Error: el logaritmo solo se calcula para numeros positivos.")
            else:
                print(f"Resultado: {math.log10(a)}")

        elif opcion == "8":
            a = pedir_numero("Numero: ")
            if a <= 0:
                print("Error: el logaritmo solo se calcula para numeros positivos.")
            else:
                print(f"Resultado: {math.log(a)}")

        elif opcion == "9":
            a = pedir_numero("Angulo en grados: ")
            print(f"Resultado: {math.sin(math.radians(a))}")

        elif opcion == "10":
            a = pedir_numero("Angulo en grados: ")
            print(f"Resultado: {math.cos(math.radians(a))}")

        elif opcion == "11":
            a = pedir_numero("Angulo en grados: ")
            print(f"Resultado: {math.tan(math.radians(a))}")

        elif opcion == "12":
            a = pedir_numero("Numero: ")
            print(f"Resultado: {abs(a)}")

        elif opcion == "13":
            a = int(pedir_numero("Numero entero: "))
            if a < 0:
                print("Error: el factorial no existe para numeros negativos.")
            else:
                print(f"Resultado: {math.factorial(a)}")

        else:
            print("Opcion no valida, intenta de nuevo.")

calculadora()
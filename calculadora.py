# Calculadora con menú de operaciones básicas

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: No se puede dividir por cero"

def potencia(a, b):
    return a ** b

def raiz_cuadrada(a):
    if a >= 0:
        return a ** 0.5
    else:
        return "Error: No se puede calcular raíz cuadrada de número negativo"

def modulo(a, b):
    return a % b

def mostrar_menu():
    print("\n" + "="*40)
    print("       MENÚ DE CALCULADORA")
    print("="*40)
    print("1. Suma (+)")
    print("2. Resta (-)")
    print("3. Multiplicación (*)")
    print("4. División (/)")
    print("5. Potencia (^)")
    print("6. Raíz cuadrada (√)")
    print("7. Módulo (%)")
    print("8. Salir")
    print("="*40)

def calculadora():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-8): ")
        
        if opcion == "8":
            print("¡Gracias por usar la calculadora!")
            break
        
        if opcion in ["1", "2", "3", "4", "5", "7"]:
            try:
                num1 = float(input("Ingrese el primer número: "))
                num2 = float(input("Ingrese el segundo número: "))
                
                if opcion == "1":
                    print(f"Resultado: {num1} + {num2} = {suma(num1, num2)}")
                elif opcion == "2":
                    print(f"Resultado: {num1} - {num2} = {resta(num1, num2)}")
                elif opcion == "3":
                    print(f"Resultado: {num1} * {num2} = {multiplicacion(num1, num2)}")
                elif opcion == "4":
                    print(f"Resultado: {num1} / {num2} = {division(num1, num2)}")
                elif opcion == "5":
                    print(f"Resultado: {num1} ^ {num2} = {potencia(num1, num2)}")
                elif opcion == "7":
                    print(f"Resultado: {num1} % {num2} = {modulo(num1, num2)}")
            except ValueError:
                print("Error: Por favor ingrese números válidos")
        
        elif opcion == "6":
            try:
                num = float(input("Ingrese el número: "))
                print(f"Resultado: √{num} = {raiz_cuadrada(num)}")
            except ValueError:
                print("Error: Por favor ingrese un número válido")
        
        else:
            print("Opción inválida. Por favor seleccione una opción del 1 al 8.")

if __name__ == "__main__":
    calculadora()

# Ejemplo de Fibonacci - Sucesión de Fibonacci
# Cada número es la suma de los dos anteriores

def fibonacci(n):
    """Retorna el n-ésimo número de la sucesión de Fibonacci"""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

def mostrar_serie(cantidad):
    """Muestra la serie de Fibonacci hasta la cantidad especificada"""
    print(f"Serie de Fibonacci (primeros {cantidad} números):")
    for i in range(cantidad):
        print(fibonacci(i), end=" ")
    print()

# Ejemplo de uso
if __name__ == "__main__":
    mostrar_serie(10)
    print(f"\nEl número 10 en la serie de Fibonacci es: {fibonacci(10)}")

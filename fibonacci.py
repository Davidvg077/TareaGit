# Fibonacci - Ingresa un número y sale la secuencia

def fibonacci(num):
    """Retorna la serie de Fibonacci hasta el número de elementos especificado"""
    serie = []
    a, b = 0, 1
    for _ in range(num):
        serie.append(a)
        a, b = b, a + b
    return serie

# Programa principal
if __name__ == "__main__":
    n = int(input("Ingrese un número: "))
    print(f"Serie de Fibonacci: {fibonacci(n)}")

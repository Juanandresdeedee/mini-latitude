def calculator(a, b, operation):
    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            raise ZeroDivisionError(
                "No se puede dividir por cero: el divisor es 0."
            )
        return a / b

    if operation == "power":
        return a ** b

    raise ValueError(f"Operación desconocida: {operation}")
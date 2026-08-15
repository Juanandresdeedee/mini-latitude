def analyze_trace(trace):
    if trace["status"] == "success":
        return {
            "problem": None,
            "cause": None,
            "recommendation": "No se detectaron errores.",
        }

    if trace.get("error_type") == "ZeroDivisionError":
        return {
            "problem": "División por cero.",
            "cause": "El segundo número usado en la división es 0.",
            "recommendation": "Validar el divisor antes de realizar la división.",
        }

    return {
        "problem": trace.get("error_type", "Error desconocido"),
        "cause": trace.get("error_message", "No hay detalles."),
        "recommendation": "Revisar el trace y el código relacionado.",
    }
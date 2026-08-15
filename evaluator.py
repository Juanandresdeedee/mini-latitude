def evaluate_trace(trace):
    if trace["status"] == "success":
        return {
            "passed": True,
            "score": 1.0,
            "reason": "La ejecución terminó correctamente.",
        }

    if trace.get("error_type") == "ZeroDivisionError":
        return {
            "passed": True,
            "score": 1.0,
            "reason": (
                "La división por cero fue detectada "
                "y manejada como un error esperado."
            ),
        }

    return {
        "passed": False,
        "score": 0.0,
        "reason": (
            f"Falló con {trace.get('error_type')}: "
            f"{trace.get('error_message')}"
        ),
    }
    
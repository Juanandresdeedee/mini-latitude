from collections import Counter
import glob
import json


def detect_failures():
    failures = Counter()
    unsupported_operations = Counter()

    for trace_file in glob.glob("traces/*.json"):
        try:
            with open(trace_file) as file:
                trace = json.load(file)

            evaluation = trace.get("evaluation", {})

            if evaluation.get("passed") is False:
                error_type = trace.get("error_type")

                if error_type:
                    failures[error_type] += 1

                if error_type == "ValueError":
                    input_data = trace.get("input", {})
                    operation = input_data.get("operation")

                    if operation:
                        unsupported_operations[operation] += 1

        except (json.JSONDecodeError, OSError):
            continue

    return failures, unsupported_operations


def generate_failure_report():
    failures, unsupported_operations = detect_failures()

    if not failures:
        return "No se detectaron fallos."

    lines = ["=== MINI-LATITUDE FAILURE REPORT ==="]

    for error_type, count in failures.most_common():
        lines.append("")
        lines.append(f"Error: {error_type}")
        lines.append(f"Ocurrencias: {count}")

        if error_type == "ZeroDivisionError":
            lines.append("Problema: División por cero.")
            lines.append(
                "Causa probable: el divisor recibió el valor 0."
            )
            lines.append(
                "Recomendación: validar el divisor antes de realizar la división."
            )

        elif error_type == "ValueError":
            lines.append("Problema: operación no soportada.")

            if unsupported_operations:
                for operation, operation_count in unsupported_operations.most_common():
                    lines.append(
                        f"Operación problemática: {operation}"
                    )
                    lines.append(
                        f"Ocurrencias de '{operation}': {operation_count}"
                    )
                    lines.append(
                        f"Recomendación: considerar agregar soporte para '{operation}' en tools.py."
                    )

            else:
                lines.append(
                    "Causa probable: calculator() recibió una operación desconocida."
                )
                lines.append(
                    "Recomendación: revisar los traces relacionados."
                )

        else:
            lines.append("Problema: error todavía no clasificado.")
            lines.append(
                "Recomendación: revisar los traces relacionados."
            )

    return "\n".join(lines)


if __name__ == "__main__":
    print(generate_failure_report())
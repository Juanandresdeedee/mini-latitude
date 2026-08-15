import json
from collections import Counter
from pathlib import Path


TRACE_DIR = Path("traces")


def detect_failures():
    error_types = []

    for trace_file in TRACE_DIR.glob("trace_*.json"):
        with open(trace_file) as file:
            trace = json.load(file)

        evaluation = trace.get("evaluation", {})

        if (
            trace.get("status") == "error"
            and evaluation.get("passed") is False
        ):
            error_types.append(
                trace.get("error_type", "UnknownError")
            )

    return Counter(error_types)


def build_failure_report():
    failures = detect_failures()

    if not failures:
        return "No se detectaron fallos."

    lines = ["=== FAILURE REPORT ==="]

    for error_type, count in failures.most_common():
        lines.append("")
        lines.append(f"Error: {error_type}")
        lines.append(f"Ocurrencias: {count}")

        if error_type == "ZeroDivisionError":
            lines.append("Problema: División por cero.")
            lines.append("Causa probable: el divisor recibió el valor 0.")
            lines.append(
                "Recomendación: validar el divisor antes de realizar la división."
            )
        else:
            lines.append("Problema: error todavía no clasificado.")
            lines.append(
                "Recomendación: revisar los traces relacionados."
            )

    return "\n".join(lines)
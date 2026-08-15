from failure_detector import detect_failures


def generate_improvement_proposals():
    failures, unsupported_operations = detect_failures()

    proposals = []

    if not failures:
        return ["No hay mejoras urgentes detectadas."]

    for operation, count in unsupported_operations.most_common():
        if operation == "power":
            proposals.append(
                {
                    "problem": f"La operación '{operation}' no está soportada.",
                    "occurrences": count,
                    "target_file": "tools.py",
                    "proposal": (
                        'Agregar soporte para "power" dentro de calculator().'
                    ),
                    "suggested_code": (
                        'if operation == "power":\n'
                        '    return a ** b'
                    ),
                }
            )
        else:
            proposals.append(
                {
                    "problem": f"La operación '{operation}' no está soportada.",
                    "occurrences": count,
                    "target_file": "tools.py",
                    "proposal": (
                        f"Revisar si debe agregarse soporte para '{operation}'."
                    ),
                    "suggested_code": None,
                }
            )

    if not proposals:
        proposals.append(
            {
                "problem": "No se detectaron capacidades faltantes conocidas.",
                "occurrences": 0,
                "target_file": None,
                "proposal": "No se propone ningún cambio automático.",
                "suggested_code": None,
            }
        )

    return proposals


def print_improvement_report():
    proposals = generate_improvement_proposals()

    print("=== MINI-LATITUDE IMPROVEMENT PROPOSALS ===")

    for proposal in proposals:
        if isinstance(proposal, str):
            print(proposal)
            continue

        print()
        print(f"Problema: {proposal['problem']}")
        print(f"Ocurrencias: {proposal['occurrences']}")
        print(f"Archivo objetivo: {proposal['target_file']}")
        print(f"Propuesta: {proposal['proposal']}")

        if proposal["suggested_code"]:
            print("Código sugerido:")
            print(proposal["suggested_code"])


if __name__ == "__main__":
    print_improvement_report()